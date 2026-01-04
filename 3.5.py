class TV:
    def __init__(self):
        self.is_on = False
        self.channel_no = 1
        self.channels = []

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def set_channel(self, new_channel_no):
        self.channel_no = new_channel_no

    def set_channels(self, channels_list):
        self.channels = channels_list

    def show_status(self):
        if self.is_on:
            if 1 <= self.channel_no <= len(self.channels):
                name = self.channels[self.channel_no - 1]
                print(f"TV is on, channel {self.channel_no} ({name})")
            else:
                print(f"TV is on, channel {self.channel_no}")
        else:
            print("TV is off")


tv = TV()

tv.turn_on()

tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "TVN24", "Discovery", "HBO"])

tv.set_channel(1)
tv.show_status()   

tv.set_channel(4)
tv.show_status()   

tv.set_channel(7)
tv.show_status()   

tv.set_channel(8)
tv.show_status()  

tv.set_channel(3)
tv.show_status()   

tv.turn_off()
tv.show_status()   