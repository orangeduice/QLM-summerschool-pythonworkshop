import nidaqmx
import numpy as np
from nidaqmx.constants import AcquisitionType, READ_ALL_AVAILABLE
from numpy import floating
import time as time
from matplotlib import pyplot as plt

class ADCNIControl:
    """ High-level class used to communicate with the National Instruments
    Analog to Digital Convertor USB-6009. Please check the original
    documentation for technical details about the product.

    Attributes:
        device_number: Number of the device connected to the local machine.
            If only one device is connected, this will always be 1.
        channel_number: Channel number from where the voltage data will be
            recorded. A full list of the available channels is given in the
            global variable available_channels.
        sampling_rate: Number of samples per second to be recorded from the
            channel.
    """
    available_channels = ['ai0', 'ai1', 'ai2', 'ai3', 'ao1', 'ao2']

    def __init__(self, device_number: int) -> None:
        self.device_number = device_number
        self._channel_number = None
        self._sampling_rate = None

    @property
    def channel_number(self):
        """The channel number of the ADC instrument. All the voltage data
        will be recorded from this channel"""
        return self._channel_number

    @channel_number.setter
    def channel_number(self, channel_number: str) -> None:
        """Sets the channel number."""
        if channel_number in self.available_channels:
            self._channel_number = channel_number
        else:
            # make sure that the channel number is one of the available ones
            raise ValueError(
                f'Wrong channel number: {channel_number}. Available channels '
                f'are {self.available_channels}')

    @property
    def sampling_rate(self):
        """The sampling rate of the ADC instrument."""
        return self._sampling_rate

    @sampling_rate.setter
    def sampling_rate(self, sampling_rate: float) -> None:
        self._sampling_rate = sampling_rate

    def collect_voltage_data(self, n_datapoints: int = 10) -> np.ndarray:
        """ Collects voltage data from the ADC instrument.

        Args:
            n_datapoints: Number of voltage data points to collect in one go
                (must be greater than or equal to 2).

        Returns:
            Numpy array the voltage datapoints (measured in V).

        """
        # start the NIDaqMX task
        with nidaqmx.Task() as task:

            # access the right channel of the device
            task.ai_channels.add_ai_voltage_chan(
                f"Dev{self.device_number}/{self.channel_number}",
            )

            # retrieve the voltage data
            task.timing.cfg_samp_clk_timing(rate=self.sampling_rate,
                                            sample_mode=AcquisitionType.FINITE,
                                            samps_per_chan=n_datapoints)
            voltage_data = task.read(READ_ALL_AVAILABLE)

        return np.array(voltage_data)

    def collect_live_voltage_data(self, **kwargs) -> floating:
        """ Collects that last voltage datapoints and averages over them.

        Args:
            **kwargs: Arguments passed to collect_voltage_data method.

        Returns:
            Float representing the live voltage datapoint (measured in V).
        """
        # retrieve the last voltage data
        voltage_data = self.collect_voltage_data(**kwargs)

        # average the data and return it
        return np.mean(voltage_data)

    def plot_live_data(self, **kwargs) -> None:
         """ Plots the live voltage data from the ADC.

         Args:
             **kwargs: Arguments passed to collect_data method.
         """
         # all the recorded voltage data
         all_recorded_voltage_data = []

         # all the recorded time data
         all_recorded_time_data = []

         # turn on interactive mode for matplotlib
         plt.ion()

         # start the figure
         fig, ax = plt.subplots()

         # set the line for data
         data_line, = ax.plot([], [], marker='o', color='red',
                              label='live voltage data')

         # set the title of the plot
         ax.set_title('Live voltage of the NI ADC instrument')

         # set the x and y labels of the figure
         ax.set_ylabel('Voltage (V)')
         ax.set_xlabel('Time (s)')

         # start time
         start_time = time.time()

         # Keep acquiring data as long as this variable is True
         acquire_live_data = {"state": True}

         # Define key press handler (needed to quite live plotting when
         # key 1 is pressed)
         def on_key(event):
             if event.key == 'q':
                 print("Stopped acquiring live data!")
                 acquire_live_data['state'] = False

         # Connect key press event to the figure
         fig.canvas.mpl_connect('key_press_event', on_key)

         # start acquiring live data
         print("Started acquiring live data!")
         while acquire_live_data['state']:

             # current time
             current_time = time.time() - start_time
             all_recorded_time_data.append(current_time)

             # current voltage data
             current_voltage_data = self.collect_live_voltage_data(**kwargs)
             all_recorded_voltage_data.append(current_voltage_data)

             # plot the data
             data_line.set_xdata(all_recorded_time_data)
             data_line.set_ydata(all_recorded_voltage_data)

             # rescale axis every time after plotting
             ax.relim()
             ax.autoscale_view()

             # show the legend and pause
             plt.legend(loc='upper right')
             plt.pause(0.1)

         # stop the plt interactive
         plt.ioff()



if __name__ == "__main__":
    # create a ADCNIControl object
    test_device = ADCNIControl(device_number=1)

    # Set the channel number
    test_device.channel_number = 'ai0'

    # Set the sampling rate
    test_device.sampling_rate = 1000

    # plot the live data
    test_device.plot_live_data(n_datapoints=2)