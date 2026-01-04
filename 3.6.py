class TV:
    def __init__(self):
        self.is_on = False
        self.channel_no = 1
        self.channels = []
        self.volume = 0             

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def set_channel(self, new_channel_no):
        self.channel_no = new_channel_no

    def set_channels(self, channels_list):
        self.channels = channels_list

    def volume_up(self):
        if self.volume < 10:
            self.volume += 1

    def volume_down(self):
        if self.volume > 0:
            self.volume -= 1

    def show_status(self):
        if self.is_on:
            channel_info = self.channel_no
            if 1 <= self.channel_no <= len(self.channels):
                channel_info = f"{self.channel_no} ({self.channels[self.channel_no-1]})"
            print(f"TV is on, channel {channel_info}, volume {self.volume}")
        else:
            print("TV is off")


tv = TV()

tv.turn_on()
tv.show_status()          

tv.volume_up()
tv.volume_up()
tv.volume_up()
tv.show_status()          

tv.volume_up()
tv.volume_up()
tv.volume_up()
tv.volume_up()
tv.volume_up()
tv.volume_up()
tv.volume_up()
tv.volume_up()             
tv.show_status()           

tv.volume_down()
tv.volume_down()
tv.show_status()           

tv.turn_off()
tv.show_status()           