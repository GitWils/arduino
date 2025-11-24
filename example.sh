#!/bin/bash

case "$1" in
	alert )
		echo "This will exec on alert"
		echo "$(date '+%H:%M:%S %d.%m.%Y') Початок тривоги" >> /home/wilson/Programming/Python/arduino/logs.txt
        python3 /home/wilson/Programming/Python/arduino/main.py
		case "$2" in
			air )
				echo "This will exec on air alert"
			;;
			artillery )
				echo "This will exec on artillery alert"
			;;
			urbanFights )
				echo "This will exec on urbanFights alert"
			;;
			chemical )
				echo "This will exec on chemical alert"
			;;
			nuclear )
				echo "This will exec on nuclear alert"
			;;
		esac
	;;
	off )
		echo "This will exec on off"
		echo "$(date '+%H:%M:%S %d.%m.%Y') Закінчення тривоги" >> /home/wilson/Programming/Python/arduino/logs.txt
        echo " "
        python3 /home/wilson/Programming/Python/arduino/main.py
		case "$2" in
			air )
				echo "This will exec on air alert off"
			;;
			artillery )
				echo "This will exec on artillery alert off"
			;;
			urbanFights )
				echo "This will exec on urbanFights alert off"
			;;
			chemical )
				echo "This will exec on chemical alert off"
			;;
			nuclear )
				echo "This will exec on nuclear alert off"
			;;
		esac
	;;
	signalState )
		echo "This will exec on signalState events"
		case "$2" in
			renewed )
				echo "This will exec when client renew signal with alerts server"
			;;
			lost )
				echo "This will exec when client lost signal with alerts server"
			;;
		esac
	;;
esac
