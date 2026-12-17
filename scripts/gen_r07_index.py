#!/usr/bin/env python3
"""第 2 层 R07 站点索引 / 导航 / manifest 生成器（动态扫描真实文档，不硬编码数量）。

用法:
  python3 tools/gen_r07_index.py --docs /opt/study-wiki/app/docs --out data

输出（覆盖 data/ 下索引为 R01–R07 最新版，保留 gen_r06_index.py 等前几轮生成器可复现基线）:
  index.json            R07 与累计计数、分支/章节/模块/平台树、标签分面、去重与分片清单
  nav.json              顶部导航与六栏目/Rust/AI/平台导航树（含 R01–R07 分轮与累计）
  manifest.json         round=R07 的 manifest（校验版本、计数、时间、九科基线哈希）
  entries/<name>.json   9 个条目分片（A 六栏目、rust、ai-coding、platforms），含累计全部内容页
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import time
from collections import Counter, defaultdict

import yaml

SCHEMA_VERSION = 6
ROUND = "R07"
ROUNDS = ["R01", "R02", "R03", "R04", "R05", "R06", "R07"]
LAYER = 2
THEME = "存储 / 文件系统 / OTA"

EXT_RE = re.compile(r"\.(md|mdx)$", re.I)
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", re.S)
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
A_PREFIX = {"hardware": "HW", "software": "SW", "course": "CR", "chips": "CH", "reference": "RF", "quickstart": "QS"}
A_COLUMNS = ["hardware", "software", "course", "chips", "reference", "quickstart"]

A_PLAN = {"hardware": 2140, "software": 1930, "course": 915, "chips": 510, "reference": 610, "quickstart": 615}

A_BATCH_LABELS_R03 = {
    "HW-01": "开发板总线接口与排针/复用入门", "HW-02": "I2C 硬件基础：开漏/上拉/波特率/地址/仲裁",
    "HW-03": "SPI 硬件基础：四线/三线/CPOL/CPHA/QSPI", "HW-04": "UART 硬件基础：TTL/RS232/RS485/流控/隔离",
    "HW-05": "CAN/CAN FD 硬件基础：收发器/终端/拓扑/LIN", "HW-06": "总线保护与 EMC/布局",
    "HW-07": "总线模块与传感器接线", "HW-08": "隔离总线与工业接口", "HW-09": "总线一致性测试与生产",
    "HW-10": "总线调试与排错案例",
    "SW-01": "C/C++/Python 总线编程入门", "SW-02": "Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can",
    "SW-03": "I2C 驱动与协议", "SW-04": "SPI 驱动与协议", "SW-05": "UART 与串口协议",
    "SW-06": "CAN/CAN FD 协议栈", "SW-07": "总线测试/调试/性能", "SW-08": "协议栈与 RTOS 并发",
    "SW-09": "上位机/GUI 与数据管道",
    "CR-01": "l0–l7 既有八级课程总线专题深化", "CR-02": "课程总览与通信总线能力地图深化",
    "CR-03": "l0–l7 总线专题导学与衔接", "CR-04": "嵌入式全栈学习路线之通信总线阶段",
    "CR-05": "硬件设计路线之接口/保护/EMC 阶段", "CR-06": "Rust 系统与嵌入式路线之总线驱动",
    "CR-07": "Linux 驱动路线之 I2C/SPI/UART/CAN 子系统", "CR-08": "AI 硬件与边缘 AI 路线之传感器总线",
    "CR-09": "项目实战与故障排查路线", "CR-10": "量产认证、面试与总线能力地图",
    "CH-01": "STM32 全系 I2C/SPI/USART/LPUART/FDCAN", "CH-02": "ESP 家族 I2C/SPI/QSPI/UART/TWAI/RS485",
    "CH-03": "RP2040/RP2350 I2C/SPI/UART/PIO 与 CAN 扩展", "CH-04": "nRF52/53/54 TWIM/TWIS/SPIM/SPIS/UARTE",
    "CH-05": "AVR/8051/MSP430 USART/SPI/TWI/USI/eUSCI", "CH-06": "RISC-V 与国产 MCU 总线外设差异",
    "CH-07": "Linux SoC I2C/SPI/UART/CAN 控制器与 pinmux",
    "RF-01": "速查表入口与通信总线主题导航", "RF-02": "总线引脚映射/复用/电平/上拉总览",
    "RF-03": "总线模块接线", "RF-04": "跨型号总线 API 与寄存器对照/移植指南",
    "RF-05": "总线错误码与故障索引", "RF-06": "总线寄存器/时钟/中断/DMA/过滤表",
    "RF-07": "时序图与数据手册阅读", "RF-08": "跨平台差异、勘误与总线一致性验证清单",
    "QS-01": "ESP-IDF 总线首例：i2c_master/spi_master/uart/TWAI",
    "QS-02": "Arduino/PlatformIO/Mixly：Wire/SPI/Serial/CAN 首例",
    "QS-03": "STM32CubeIDE：HAL I2C/SPI/UART/FDCAN 首例",
    "QS-04": "RP2040 SDK/MicroPython：I2C/SPI/UART 首例",
    "QS-05": "nRF Connect SDK/Zephyr：I2C/SPI/UART 首例",
    "QS-06": "Linux 开发板：i2c-tools/spidev/串口/SocketCAN", "QS-07": "总线首例排错",
}
A_BATCH_LABELS_R04 = {
    "HW-01": "开发板模拟/电源接口与排针入门", "HW-02": "电源基础：LDO/Buck/Boost/纹波/电源树/去耦/保护",
    "HW-03": "电池与 BMS：锂电/磷酸铁锂/充电 IC/保护板/电量计/均衡", "HW-04": "ADC/DAC 与模拟前端：基准/分压/运放/滤波/校准",
    "HW-05": "电机与执行器：有刷/BLDC/步进/H 桥/栅极驱动/编码器", "HW-06": "传感器模拟测量：电桥/热电偶/RTD/4–20mA/霍尔/隔离",
    "HW-07": "电源与电机保护及 EMC：TVS/浪涌/急停/布局/散热", "HW-08": "电源与电机测试测量：万用表/示波器/电子负载/电流探头",
    "HW-09": "系统热设计与电池/电机结构：散热/热阻/电池仓/载流", "HW-10": "电源/电机/电池调试与排错案例",
    "SW-01": "C/C++/Python 模拟与电机编程入门", "SW-02": "Rust 模拟/PWM/电机控制与 embedded-hal",
    "SW-03": "ADC 采样与信号处理：过采样/滤波/校准/DMA/混叠", "SW-04": "PWM/电机控制算法：死区/PID/编码器/SVPWM/FOC",
    "SW-05": "电源管理与电池算法：库仑计数/OCV/充电状态机/均衡", "SW-06": "实时控制与 RTOS 并发：控制周期/ISR/定时器/DMA/看门狗",
    "SW-07": "测试/标定/性能：ADC 线性与噪声/PWM 死区/电机台架/电池循环", "SW-08": "协议栈/安全与电源：CAN/Modbus/过流过温保护",
    "SW-09": "上位机/GUI 与数据管道：实时曲线/PID 整定/日志/MQTT",
    "CR-01": "l0–l7 既有八级课程模拟/电源/电机专题深化", "CR-02": "课程总览与模拟/电源/电机能力地图深化",
    "CR-03": "l0–l7 模拟/电源/电机专题导学与衔接", "CR-04": "嵌入式全栈学习路线之模拟/电源/电机阶段",
    "CR-05": "硬件设计路线之电源/驱动/热/EMC 阶段", "CR-06": "Rust 系统与嵌入式路线之 ADC/PWM/电机控制",
    "CR-07": "Linux 驱动路线之 ADC/PWM/IIO/hwmon/电源管理", "CR-08": "AI 硬件与边缘 AI 路线之模拟采集与电机控制",
    "CR-09": "电源/电机/电池项目实战与故障排查路线", "CR-10": "量产认证、面试与电源电机电池能力地图",
    "CH-01": "STM32 全系 ADC/DAC/OPAMP/COMP/TIM/HRTIM/电机与电源管理", "CH-02": "ESP 家族 ADC/DAC/LEDC/MCPWM/PCNT/温度/电源域",
    "CH-03": "RP2040/RP2350 ADC/PWM/温度传感器/电源管理与时钟", "CH-04": "nRF52/53/54 SAADC/PWM/PPI/TIMER/NFCT/电源调节器",
    "CH-05": "AVR/8051/MSP430 ADC/PWM/定时器/比较器/基准/低功耗", "CH-06": "RISC-V 与国产 MCU 模拟/PWM/OPAMP/电源管理差异",
    "CH-07": "Linux SoC ADC/IIO/PWM/thermal/regulator/电源域与设备树",
    "RF-01": "速查表入口与模拟/电源/电机主题导航", "RF-02": "引脚映射与 ADC/PWM/电源/电机驱动引脚总览",
    "RF-03": "模块接线：分压/运放/电机驱动/编码器/电池充电/继电器", "RF-04": "跨型号 ADC/PWM/电源管理 API 与移植指南",
    "RF-05": "错误码与故障索引：ADC/PWM/电机/充电/过温/短路保护", "RF-06": "寄存器/基准/时钟/电源树/电机定时器寄存器与手册章节",
    "RF-07": "时序与数据手册阅读：ADC/PWM 死区/上电软启动/相电流采样", "RF-08": "跨平台差异/勘误/电源与电机验证清单",
    "QS-01": "ESP-IDF 模拟/PWM 首例：ADC/DAC/LEDC/MCPWM/DMA", "QS-02": "Arduino/PlatformIO/Mixly：analogRead/analogWrite/PWM/电机驱动",
    "QS-03": "STM32CubeIDE：ADC/DAC/PWM/定时器/运放/基准源首例", "QS-04": "RP2040 SDK/MicroPython：ADC/PWM/电机小例与电源温度",
    "QS-05": "nRF Connect SDK：SAADC/PWM/PPI/低功耗采样与 RTT 输出", "QS-06": "Linux 开发板：IIO ADC/PWM/thermal/regulator/hwmon/电机 HAT",
    "QS-07": "模拟/PWM/电机首例排错",
}
A_BATCH_LABELS_R05 = {
    "HW-01": "开发板无线/网络接口与排针/天线布局入门",
    "HW-02": "RF 基础与天线：2.4GHz/Sub-GHz/净空/50Ω/驻波/回波损耗",
    "HW-03": "Wi-Fi 硬件：2.4/5GHz/PA-LNA/供电去耦/射频前端/共存屏蔽",
    "HW-04": "BLE/Thread/Zigbee/802.15.4 硬件：2.4GHz SoC/匹配/晶振/低功耗",
    "HW-05": "以太网硬件：PHY/MAC/RMII/MII/网络变压器/RJ45/PoE/ESD",
    "HW-06": "蜂窝/GNSS/LoRa/NFC 硬件：4G/5G/SIM/GNSS/LoRa/NFC 线圈",
    "HW-07": "无线/网络 EMC/认证与测试：传导/辐射/杂散/CE/FCC/SRRC/屏蔽",
    "HW-08": "网络接口与保护：RJ45 隔离/PoE/USB-Ethernet/RS485/防雷/隔离电源",
    "HW-09": "无线网络部署与测量：频谱仪/网分/Smith 圆图/场强/吞吐/延迟/功耗",
    "HW-10": "调试与排错案例：Wi-Fi/BLE/以太网/LoRa/GNSS/NFC 故障",
    "SW-01": "C/C++/Python 网络编程入门：socket/TCP/UDP/HTTP/MQTT/WebSocket",
    "SW-02": "Rust 网络/无线与 embedded-networking：std::net/tokio/mqtt/smoltcp",
    "SW-03": "TCP/IP 与网络协议栈：分层/IP/TCP/UDP/DHCP/ARP/DNS/MTU/NAT",
    "SW-04": "应用层协议：HTTP/REST/MQTT/CoAP/WebSocket/TLS/JSON/CBOR/Protobuf",
    "SW-05": "无线协议栈与配网：Wi-Fi/BLE GATT/Thread/Matter/Zigbee/LoRaWAN/OTA",
    "SW-06": "嵌入式网络并发与 RTOS：LwIP/多任务 socket/事件循环/重连退避/低功耗",
    "SW-07": "测试/调试/性能：Wireshark/tcpdump/iperf/弱网/压力/功耗/CI mock",
    "SW-08": "安全与云平台：TLS 双向认证/安全启动/密钥/MQTT TLS/云 IoT/设备影子",
    "SW-09": "网关/上位机/GUI：串口/Modbus/BLE 到 Wi-Fi/MQTT 网关/Web 配置/OTA",
    "CR-01": "l0–l7 既有八级课程无线/网络/协议专题深化",
    "CR-02": "课程总览与无线/网络/协议能力地图深化",
    "CR-03": "l0–l7 无线/网络/协议导学与衔接",
    "CR-04": "嵌入式全栈学习路线之无线/网络/协议阶段",
    "CR-05": "硬件设计路线之 RF/天线/EMC/认证阶段",
    "CR-06": "Rust 系统与嵌入式路线之网络/协议/异步",
    "CR-07": "Linux 驱动路线之 Wi-Fi/BLE/网络协议栈子系统",
    "CR-08": "AI 硬件与边缘 AI 路线之联网采集/边缘推理回传",
    "CR-09": "项目实战与故障排查路线：配网/断连/入网/延迟/抓包/证书",
    "CR-10": "量产认证、面试与能力地图：无线认证/网络安全/协议面试",
    "CH-01": "STM32 全系 ETH/USB/SPI 外接 Wi-Fi/BLE/LoRa/CAN/LwIP",
    "CH-02": "ESP 家族 Wi-Fi/BLE/802.15.4/Thread/Zigbee/ESP-NOW/配网/OTA",
    "CH-03": "RP2040/RP2350 Pico W CYW43439/SPI 网络模组/lwIP/MQTT",
    "CH-04": "nRF52/53/54 BLE/Thread/Zigbee/802.15.4/Radio/网络核/NFC",
    "CH-05": "AVR/8051/MSP430 UART/SPI 外接 Wi-Fi/BLE/LoRa/NRF24/Modbus",
    "CH-06": "RISC-V 与国产 MCU Wi-Fi/BLE/以太网/蜂窝 SoC/协议栈对比",
    "CH-07": "Linux SoC Wi-Fi/BLE 模组驱动/wpa_supplicant/BlueZ/以太网/4G/防火墙",
    "RF-01": "速查表入口与无线/网络主题入口",
    "RF-02": "引脚映射与无线模块/网络接口接线引脚总览",
    "RF-03": "模块接线：Wi-Fi/BLE/LoRa/NFC/GNSS/以太网 PHY/RJ45/PoE",
    "RF-04": "跨型号无线/网络 API 与移植指南",
    "RF-05": "网络/无线错误码与故障索引",
    "RF-06": "寄存器/射频校准/协议栈配置/端口/AT 指令与手册章节",
    "RF-07": "时序与数据手册阅读：SPI/PHY/RF/天线匹配/以太网链路/BLE 连接间隔",
    "RF-08": "跨平台差异/勘误/无线与网络验证清单",
    "QS-01": "ESP-IDF 无线首例：Wi-Fi STA/AP/BLE/ESP-NOW/HTTP/MQTT/OTA",
    "QS-02": "Arduino/PlatformIO/Mixly：Wi-Fi/BLE/MQTT/HTTP 首例与库配置",
    "QS-03": "STM32 + Wi-Fi/以太网模组首例：LwIP/AT/HTTP/MQTT",
    "QS-04": "RP2040/Pico W：Wi-Fi/BLE/MQTT 首例与 MicroPython 网络",
    "QS-05": "nRF Connect SDK：BLE/Thread 首例与 RTT 日志",
    "QS-06": "Linux 开发板：Wi-Fi/BLE/4G/以太网/wpa_supplicant/BlueZ/iptables/抓包",
    "QS-07": "联网首例排错：配网/认证/证书/DNS/防火墙/AP 隔离/断线重连",
}

A_BATCH_LABELS_R06 = {
    'HW-01': '开发板 RTOS 硬件资源与中断控制器/SysTick/核间通信入门',
    'HW-02': 'RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/唤醒/时钟源',
    'HW-03': '中断优先级与嵌套硬件：优先级分组/抢占/子优先级/延迟抖动/向量表',
    'HW-04': '多核/多主硬件：ESP 双核/RP2040·2350/nRF53 双核/STM32H7 M7+M4/共享内存',
    'HW-05': '并发下外设共享与 DMA/总线仲裁/缓存一致性/内存屏障/双缓冲',
    'HW-06': '实时系统电源管理与看门狗：低功耗唤醒延迟/独立与窗口看门狗/电源域',
    'HW-07': '实时控制引脚/中断/定时器硬件分配：电机控制/编码器/ADC 触发/PWM 同步',
    'HW-08': '调试与 trace 硬件：SWO/ETM/ITM/DWT/逻辑分析仪/RTOS 感知调试',
    'HW-09': '实时系统 PCB/EMC/时钟/热设计：晶振稳定度/抖动/复位看门狗电路',
    'HW-10': '实时故障排查案例：优先级反转/中断饿死/栈溢出/HardFault/看门狗复位/核间死锁',
    'SW-01': 'C/C++/Python RTOS 编程入门：任务/队列/信号量/互斥量/事件组/软件定时器',
    'SW-02': 'Rust 并发与 RTOS：线程/Arc/Mutex/Embassy/RTIC/FreeRTOS-rust/Send/Sync',
    'SW-03': 'RTOS 内核与调度：任务状态/优先级/抢占/时间片/就绪队列/Idle/Tickless',
    'SW-04': '同步与通信：队列/信号量/互斥量/优先级继承/事件组/任务通知/死锁',
    'SW-05': '内存与栈：堆管理/栈溢出/MPU/内存池/静态分配/可重入/临界区',
    'SW-06': '多任务实时设计：周期任务/状态机/看门狗/低功耗/时间片与抖动',
    'SW-07': 'RTOS 测试/调试/性能：追踪/SystemView/Tracealyzer/cyclictest/WCET/负载',
    'SW-08': '协议栈并发：LwIP/MQTT/CAN/Modbus 在 RTOS 中的线程安全与队列',
    'SW-09': '上位机/GUI 与仿真：Python 仿真/可视化/日志/CLI/模型',
    'CR-01': 'l0–l7 既有八级课程 RTOS/并发/调度专题深化',
    'CR-02': '课程总览与 RTOS/并发/调度能力地图深化',
    'CR-03': 'l0–l7 RTOS/并发/调度导学与衔接',
    'CR-04': '嵌入式全栈学习路线之 RTOS 与实时系统阶段',
    'CR-05': '硬件设计路线之中断/时钟/看门狗/低功耗阶段',
    'CR-06': 'Rust 系统与嵌入式路线之并发/async/RTOS',
    'CR-07': 'Linux 驱动路线之实时调度/PREEMPT_RT/中断线程化',
    'CR-08': 'AI 硬件与边缘 AI 路线之实时采集与调度',
    'CR-09': 'RTOS 项目实战与故障排查路线',
    'CR-10': '量产认证、面试与 RTOS 能力地图',
    'CH-01': 'STM32 全系 FreeRTOS/Azure RTOS/ThreadX 与 NVIC/SysTick/RCC/PWR',
    'CH-02': 'ESP 家族 FreeRTOS SMP/双核/任务看门狗/esp_timer/中断分配',
    'CH-03': 'RP2040/RP2350 双核 FIFO/spinlock/SDK FreeRTOS SMP/alarm',
    'CH-04': 'nRF52/53/54 Zephyr RTOS/PPI/IPC/网络核/低功耗定时',
    'CH-05': 'AVR/8051/MSP430 FreeRTOS 移植/中断优先级/看门狗/时钟',
    'CH-06': 'RISC-V 与国产 MCU RTOS/中断控制器/定时器差异',
    'CH-07': 'Linux SoC PREEMPT_RT/调度/中断亲和/看门狗/时钟源',
    'RF-01': '速查表入口与 RTOS/并发/调度主题入口',
    'RF-02': '引脚/中断/定时器映射与探针接线总览',
    'RF-03': '调试探针与仪器接线：SWD/JTAG/SWO/ETM/逻辑分析仪/示波器',
    'RF-04': '跨型号 RTOS API 与移植指南：FreeRTOS/Zephyr/Embassy/RTIC/RT-Thread',
    'RF-05': 'RTOS 与并发错误码/故障索引：HardFault/栈溢出/看门狗/优先级反转',
    'RF-06': 'RTOS 寄存器/中断优先级/时钟树/看门狗/DMA 寄存器与手册章节',
    'RF-07': 'RTOS 时序与数据手册阅读：tick/中断延迟/上下文切换/WCET/看门狗超时',
    'RF-08': '跨平台 RTOS 差异/勘误与验证清单',
    'QS-01': 'ESP-IDF FreeRTOS 首例：任务/队列/互斥量/事件组/看门狗',
    'QS-02': 'Arduino/PlatformIO FreeRTOS 首例：任务/队列/定时器',
    'QS-03': 'STM32CubeMX+CubeIDE FreeRTOS 首例：任务/队列/优先级',
    'QS-04': 'RP2040 FreeRTOS 首例：双核任务/队列/定时器',
    'QS-05': 'nRF Connect SDK/Zephyr 线程首例：k_thread/队列/RTT',
    'QS-06': 'Linux 开发板实时首例：chrt/taskset/PREEMPT_RT/cyclictest',
    'QS-07': 'RTOS 首例排错：任务不运行/栈溢出/看门狗复位/优先级反转',
}


A_BATCH_LABELS_R07 = {
  'HW-01': '开发板存储接口与排针入门：SPI Flash、QSPI/OSPI、SD/TF、eMMC、EEPROM、USB Mass Storage 接口、引脚与供电',
  'HW-02': 'Flash 基础：NOR/NAND、SPI/QSPI/OSPI 接线、片选/时钟模式、写保护/状态寄存器、擦除块/页大小、寿命/坏块',
  'HW-03': 'EEPROM/FRAM 与配置存储硬件：I2C/SPI EEPROM 地址、写周期、页写、WP 引脚、电平与上拉、容量与寿命',
  'HW-04': 'SD/TF/eMMC 硬件：SDIO/SPI 模式、上拉/电平、卡检测/写保护、eMMC 供电去耦、信号完整性与走线',
  'HW-05': '文件系统存储介质与掉电保护：电源监控、掉电检测、超级电容/备份电池、写保护开关、flush 策略硬件配合',
  'HW-06': 'OTA 与启动介质硬件：双分区/双 Bank、Flash 启动引脚/BOOT、恢复按键、看门狗、OTA 状态指示、USB DFU/UART 下载',
  'HW-07': '外部存储/USB/网络存储接口：USB OTG/MSC、SD 卡槽、SPI NAND、QSPI RAM、USB 转存储桥、接口 ESD/保护',
  'HW-08': '存储可靠性与 EMC/布局：掉电写坏、文件系统损坏、电容/稳压、热插拔 ESD、EMC/辐射、长线、连接器',
  'HW-09': '存储测试与寿命验证：写入/擦除循环、掉电测试、读写速度、坏块扫描、数据保留、产线烧录/克隆',
  'HW-10': '存储与 OTA 故障排查案例：Flash ID 读不出、JEDEC ID 错、SD 卡不识别、文件系统损坏、OTA 失败重启、eMMC 不稳定',
  'SW-01': 'C/C++/Python 文件与存储编程入门：POSIX 文件 API、stdio/流、二进制格式、Flash 读写驱动、Python 文件/CSV/JSON/固件打包',
  'SW-02': 'Rust 文件/存储与 embedded-storage/flash 入门（与 B 互链不重复）：Read/Write/Erase traits、embedded-fs 概念',
  'SW-03': 'Flash 驱动与文件系统：SPI Flash 驱动、JEDEC ID、擦除/写/读/校验、LittleFS/FATFS/SPIFFS、磨损均衡、坏块',
  'SW-04': '文件系统原理与掉电一致性：日志文件系统/FAT 目录项、原子写、临时文件+rename、fsync、CRC/校验和、断电恢复',
  'SW-05': 'OTA 固件升级：分区表、A/B 双分区、差分/压缩、签名验证、回滚、断点续传、升级状态机、断电保护',
  'SW-06': '存储可靠性与数据完整性：ECC、校验和、冗余副本、日志、写入放大、坏块管理、数据恢复、版本迁移',
  'SW-07': '测试/调试/性能：Flash 吞吐/延迟、文件系统压力/掉电测试、磨损/寿命模拟、逻辑分析仪抓 SPI、CI 存储 mock',
  'SW-08': 'RTOS/网络与存储：RTOS 文件系统、FAT 并发、日志/配置存储、MQTT/HTTP OTA 下载、断网续传、安全启动',
  'SW-09': '上位机/GUI/烧录工具：固件打包/签名工具、串口/USB DFU 上位机、SD 卡镜像制作、GUI 配置导入导出、日志读取',
  'CR-01': 'l0–l7 既有八级课程逐级深化（存储/文件系统/OTA 专题课）',
  'CR-02': '课程总览与能力地图深化：存储/文件系统/OTA 能力自评、先修关系与学习时长',
  'CR-03': 'l0–l7 导学与衔接（新写）：前置知识、术语表、第一周计划、验收题',
  'CR-04': '嵌入式全栈学习路线之存储与 OTA 阶段：Flash→文件系统→掉电保护→双分区→签名升级',
  'CR-05': '硬件设计路线之 Flash/卡槽/电源掉电保护阶段：SPI/QSPI、SD/eMMC、掉电检测、双 Bank 引脚',
  'CR-06': 'Rust 系统与嵌入式路线之文件/存储/OTA：std::fs、嵌入式存储 trait、固件升级项目',
  'CR-07': 'Linux 驱动路线之 MTD/块设备/文件系统/OTA 子系统：MTD/UBI/UBIFS/ext4、A/B 升级、U-Boot',
  'CR-08': 'AI 硬件与边缘 AI 路线之模型存储/固件升级/日志：模型分区、离线更新、日志留存',
  'CR-09': '项目实战与故障排查路线：文件损坏、OTA 失败、掉电重启、坏块、空间不足排查',
  'CR-10': '量产认证、面试与能力地图：存储/OTA/安全启动面试题与产线烧录',
  'CH-01': 'STM32 全系：内部 Flash/EEPROM 模拟、Flash 分区/写保护/选项字节、QSPI/OSPI、SDIO/SDMMC、USB DFU、IAP/OTA、RDP/PCROP',
  'CH-02': 'ESP 家族：SPI Flash/QSPI/OSPI、分区表/OTA/回滚、SPIFFS/LittleFS/FAT、NVS、加密 Flash/安全启动、eFuse',
  'CH-03': 'RP2040/RP2350：XIP Flash、Bootrom/UF2、Flash 写/擦、LittleFS/FAT、OTA/双分区、SD 卡',
  'CH-04': 'nRF52/53/54：NVMC/Flash 页擦写、FDS/Settings、MCUboot/OTA、外部 QSPI、Zephyr 文件系统',
  'CH-05': 'AVR/8051/MSP430：内部 Flash/EEPROM 读写、Bootloader、ISP/IAP、EEPROM 写保护、外部 SPI Flash',
  'CH-06': 'RISC-V 与国产 MCU（GD32/CH32/HC32/BL602/BL808 等）：内部 Flash/外部 QSPI、OTA/分区、Bootloader、文件系统支持与替代对照',
  'CH-07': 'Linux SoC（RK3568/RK3588/全志）：MTD/SPI NOR/NAND、eMMC/SD、UBI/UBIFS/ext4、OTA/A-B 分区、U-Boot 环境、rootfs 升级',
  'RF-01': '速查表入口与存储/文件系统/OTA 主题入口：9 平台索引说明、表型导航、与 C 分支速查表对应',
  'RF-02': '引脚映射与 Flash/SD/eMMC/EEPROM/USB 存储接口总览：SPI/QSPI/OSPI、SDIO、卡检测与写保护',
  'RF-03': '模块接线：SPI Flash 模块、SD 卡槽、EEPROM、USB 转存储、掉电检测与超级电容',
  'RF-04': '跨型号存储/OTA API 与移植指南：Flash/FS/OTA API 对照、分区表对照、迁移检查表',
  'RF-05': '存储/OTA 错误码与故障索引：Flash ID/擦除失败、SD 错误、FS 损坏、OTA 校验失败、空间不足',
  'RF-06': '寄存器/Flash 命令/分区表/文件系统配置/手册章节索引',
  'RF-07': '时序与数据手册阅读：SPI Flash 指令/时序、SDIO、写周期、擦除时间、掉电时序',
  'RF-08': '跨平台差异/勘误/存储与 OTA 验证清单：errata、跨平台差异、掉电/寿命/升级回滚验证清单',
  'QS-01': 'ESP-IDF：分区表/NVS/SPIFFS/LittleFS/OTA/回滚首例与串口验证',
  'QS-02': 'Arduino/PlatformIO：EEPROM/SPI Flash/LittleFS/OTA 首例与库配置',
  'QS-03': 'STM32CubeIDE：内部 Flash 读写/EEPROM 模拟/外部 QSPI Flash/USB DFU 首例',
  'QS-04': 'RP2040 SDK/MicroPython：Flash/UF2/文件系统/SD 卡首例',
  'QS-05': 'nRF Connect SDK：MCUboot/DFU/设置存储/外部 Flash 首例与 RTT 日志',
  'QS-06': 'Linux 开发板：SD/eMMC/MTD/文件系统挂载/OTA 升级/根分区扩容',
  'QS-07': '存储与 OTA 首例排错：Flash 读 ID 失败、挂载失败、空间不足、OTA 校验失败、掉电重启、坏块与常见报错',
}

RUST_CHAPTERS = [
    ("c01-install-cargo", "C01 安装与 Cargo"), ("c02-syntax", "C02 基础语法与类型"),
    ("c03-ownership-move", "C03 所有权与移动"), ("c04-borrowing-references", "C04 借用与引用"),
    ("c05-lifetimes", "C05 生命周期"), ("c06-structs-enums-patterns", "C06 结构体、枚举与模式匹配"),
    ("c07-traits-generics", "C07 Trait 与泛型"), ("c08-collections-iterators", "C08 集合与迭代器"),
    ("c09-smart-pointers", "C09 智能指针"), ("c10-error-handling", "C10 错误处理"),
    ("c11-modules-crates", "C11 模块与 Crate"), ("c12-testing-quality", "C12 测试与质量"),
    ("c13-concurrency", "C13 并发编程"), ("c14-async", "C14 异步编程"),
    ("c15-macros-metaprogramming", "C15 宏与元编程"), ("c16-unsafe-ffi", "C16 Unsafe 与 FFI"),
    ("c17-no-std-embedded", "C17 no_std 与嵌入式基础"), ("c18-embassy-async-embedded", "C18 Embassy 与异步嵌入式"),
    ("c19-embedded-drivers-hal", "C19 嵌入式驱动与 HAL"), ("c20-network-systems", "C20 网络与系统编程"),
    ("c21-testing-debug-perf", "C21 测试、调试与性能"), ("c22-projects", "C22 实战项目"),
    ("c23-cross-platform-deploy", "C23 跨平台与部署"), ("c24-review-migration", "C24 综合复习与迁移"),
]
RUST_TOPICS = [
    ("r01-labs", "X-01 综合实验课", "R01", "X-01"), ("r01-errors", "X-02 错误图鉴", "R01", "X-02"),
    ("r01-api", "X-03 API 深挖", "R01", "X-03"), ("r01-exercises", "X-04 习题讲解", "R01", "X-04"),
    ("r01-toolchain", "X-05 版本与工具链", "R01", "X-05"),
    ("r02-labs", "X-01 综合实验课（R02）", "R02", "X-01"), ("r02-errors", "X-02 错误图鉴（R02）", "R02", "X-02"),
    ("r02-api", "X-03 API 深挖（R02）", "R02", "X-03"), ("r02-exercises", "X-04 习题讲解（R02）", "R02", "X-04"),
    ("r02-toolchain", "X-05 版本与工具链（R02）", "R02", "X-05"),
    ("r03-labs", "X-01 综合实验课（R03）", "R03", "X-01"), ("r03-errors", "X-02 错误图鉴（R03）", "R03", "X-02"),
    ("r03-api", "X-03 API 深挖（R03）", "R03", "X-03"), ("r03-exercises", "X-04 习题讲解（R03）", "R03", "X-04"),
    ("r03-toolchain", "X-05 版本与工具链（R03）", "R03", "X-05"),
    ("r04-labs", "X-01 综合实验课（R04）", "R04", "X-01"), ("r04-errors", "X-02 错误图鉴（R04）", "R04", "X-02"),
    ("r04-api", "X-03 API 深挖（R04）", "R04", "X-03"), ("r04-exercises", "X-04 习题讲解（R04）", "R04", "X-04"),
    ("r04-toolchain", "X-05 版本与工具链（R04）", "R04", "X-05"),
    ("r05-labs", "X-01 综合实验课（R05）", "R05", "X-01"), ("r05-errors", "X-02 错误图鉴（R05）", "R05", "X-02"),
    ("r05-api", "X-03 API 深挖（R05）", "R05", "X-03"), ("r05-exercises", "X-04 习题讲解（R05）", "R05", "X-04"),
    ("r05-toolchain", "X-05 版本与工具链（R05）", "R05", "X-05"),
    ("r06-labs", "X-01 综合实验课（R06）", "R06", "X-01"), ("r06-errors", "X-02 错误图鉴（R06）", "R06", "X-02"),
    ("r06-api", "X-03 API 深挖（R06）", "R06", "X-03"), ("r06-exercises", "X-04 习题讲解（R06）", "R06", "X-04"),
    ("r06-toolchain", "X-05 版本与工具链（R06）", "R06", "X-05"),
    ("r07-labs", "X-01 综合实验课（R07）", "R07", "X-01"), ("r07-errors", "X-02 错误图鉴（R07）", "R07", "X-02"),
    ("r07-api", "X-03 API 深挖（R07）", "R07", "X-03"), ("r07-exercises", "X-04 习题讲解（R07）", "R07", "X-04"),
    ("r07-toolchain", "X-05 版本与工具链（R07）", "R07", "X-05"),
]
AI_MODULES = [
    ("d01", "D01 总览与工具选型", "d01-overview-tools"), ("d02", "D02 上下文与提示工程", "d02-context-prompting"),
    ("d03", "D03 规格驱动开发", "d03-spec-driven"), ("d04", "D04 编辑器与 CLI 代理实战", "d04-editor-cli-agents"),
    ("d05", "D05 AI 辅助调试", "d05-ai-debugging"), ("d06", "D06 AI 辅助测试", "d06-ai-testing"),
    ("d07", "D07 AI 辅助代码审查", "d07-ai-code-review"), ("d08", "D08 AI 辅助重构与迁移", "d08-ai-refactoring"),
    ("d09", "D09 MCP / 工具调用 / Agent / Skills", "d09-mcp-agent-skills"), ("d10", "D10 知识库与 RAG", "d10-knowledge-rag"),
    ("d11", "D11 本地与云端模型选型", "d11-model-selection"), ("d12", "D12 成本与配额管理", "d12-cost-quota"),
    ("d13", "D13 安全、隐私与合规许可", "d13-security-compliance"), ("d14", "D14 幻觉与事实核验", "d14-hallucination-verification"),
    ("d15", "D15 嵌入式与硬件开发场景", "d15-embedded-hardware"), ("d16", "D16 团队流程与治理", "d16-team-governance"),
    ("d17", "D17 实测案例库", "d17-case-studies"), ("d18", "D18 清单与模板库", "d18-checklists-templates"),
    ("d19", "D19 评测与持续改进", "d19-evaluation-improvement"), ("d20", "D20 维护与误区", "d20-maintenance-antipatterns"),
]
AI_PLAN_R03 = {m[0].upper(): 70 for m in AI_MODULES}
for _k, _v in {"D02": 180, "D03": 60, "D04": 180, "D15": 25, "D17": 25}.items():
    AI_PLAN_R03[_k] = _v
for _m in AI_MODULES:
    _id = _m[0].upper()
    if _id not in ("D01", "D02", "D03", "D04", "D15", "D17"):
        AI_PLAN_R03[_id] = 20
AI_PLAN_R04 = {"D01": 70, "D02": 70, "D03": 50, "D04": 230}
for _m in AI_MODULES:
    AI_PLAN_R04.setdefault(_m[0].upper(), 25)
AI_PLAN_R05 = {"D01": 60, "D02": 60, "D03": 50, "D04": 50, "D05": 220, "D06": 50,
               "D07": 25, "D08": 20, "D09": 25, "D10": 25, "D11": 20, "D12": 25, "D13": 25,
               "D14": 25, "D15": 25, "D16": 20, "D17": 25, "D18": 25, "D19": 25, "D20": 20}
AI_PLAN_R06 = {"D01": 50, "D02": 50, "D03": 50, "D04": 50, "D05": 60, "D06": 220, "D07": 50,
               "D08": 20, "D09": 25, "D10": 20, "D11": 20, "D12": 20, "D13": 25, "D14": 25,
               "D15": 20, "D16": 20, "D17": 30, "D18": 25, "D19": 20, "D20": 20}
AI_PLAN_R07 = {"D01": 50, "D02": 50, "D03": 50, "D04": 50, "D05": 50, "D06": 80, "D07": 220,
               "D08": 50, "D09": 25, "D10": 15, "D11": 15, "D12": 15, "D13": 15, "D14": 25,
               "D15": 25, "D16": 15, "D17": 15, "D18": 25, "D19": 15, "D20": 15}
PLATFORMS = [
    ("esp32", "ESP32 家族"), ("stm32", "STM32 各系列"), ("rp2040-rp2350", "RP2040 / RP2350"),
    ("nrf", "nRF52 / 53 / 54"), ("avr", "AVR / ATmega"), ("mcs51", "8051 / STC"),
    ("msp430", "MSP430"), ("linux-sbc", "Linux 开发板"), ("cross-platform", "跨平台 / 移植 / 工具链 / 错误码"),
]
PLATFORM_PLAN_R05 = {"esp32": 450, "stm32": 700, "rp2040-rp2350": 250, "nrf": 250, "avr": 300,
                     "mcs51": 250, "msp430": 250, "linux-sbc": 500, "cross-platform": 380}
PLATFORM_PLAN_R06 = dict(PLATFORM_PLAN_R05)
PLATFORM_PLAN_R07 = dict(PLATFORM_PLAN_R05)
NINE_CHEATSHEET_DIRS = ["chinese", "math", "english", "physics", "chemistry", "biology", "history", "geography", "politics", "topics"]


def now_iso():
    return dt.datetime.now(dt.timezone.utc).astimezone().isoformat(timespec="seconds")


def list_md(root, rel="", include_underscore=False):
    base = os.path.join(root, rel) if rel else root
    out = []
    if not os.path.isdir(base):
        return out
    for dp, dns, fns in os.walk(base):
        dns[:] = sorted(d for d in dns if not d.startswith(".") and (include_underscore or not d.startswith("_")))
        for f in sorted(fns):
            if f.startswith(".") or (not include_underscore and f.startswith("_")) or not EXT_RE.search(f):
                continue
            out.append(os.path.relpath(os.path.join(dp, f), root).replace(os.sep, "/"))
    return sorted(out)


def parse_frontmatter(text):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    try:
        fm = yaml.safe_load(m.group(1)) or {}
        if not isinstance(fm, dict):
            fm = {}
    except Exception:
        fm = {}
    return fm, text[m.end():]


def heading_title(body):
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def route_for(doc_id, slug=None):
    if slug:
        s = str(slug)
        return s if s.startswith("/") else "/docs/" + s
    if doc_id.endswith("/index"):
        return "/docs/" + doc_id[:-6] + "/"
    return "/docs/" + doc_id


def round_markers(body):
    return [(m.start(), m.group(1).upper()) for m in re.finditer(r"(?m)^##\s*第\s*2\s*层\s*(R0[1234567])\s*深化说明\s*$", body)]


def section_for_round(body, round_id, primary):
    marks = round_markers(body)
    by_r = {r: i for i, r in marks}
    if round_id in by_r:
        start = by_r[round_id]
        later = [i for i, r in marks if i > start]
        end = min(later) if later else len(body)
        return body[start:end]
    if not marks:
        return body
    if round_id == primary:
        return body
    first_i = marks[0][0]
    if round_id < marks[0][1]:
        return body[:first_i]
    return body


def count_points_a(body, round_id=None, primary=None):
    if round_id:
        seg = section_for_round(body, round_id, primary or round_id)
    else:
        seg = body
    return len(re.findall(r"(?m)^##\s*知识点\s*\d+", seg))


def count_points(branch, body):
    if branch == "B":
        return len(re.findall(r"(?m)^###\s*要点\s*\d+", body))
    if branch == "D":
        m = re.search(r"(?ms)^##\s*(?:核心要点|操作要点|关键结论与口径)[^\n]*\n(.*?)(?=^##\s|\Z)", body)
        if m:
            return len(re.findall(r"(?m)^\s*\d+[.、)]\s+", m.group(1)))
        return count_points_d_new(body)
    if branch == "C":
        m = re.search(r"(?ms)^##\s*(?:核心要点|12\s*个?核心要点|12\s*个?要点)[^\n]*\n(.*?)(?=^##\s|\Z)", body)
        seg = m.group(1) if m else body
        nums = [int(x) for x in re.findall(r"(?m)^\s*(\d+)[.、)]\s+", seg)]
        return len([n for n in nums if 1 <= n <= 12])
    return 0


def count_points_d_new(body):
    seq = 0
    expected = 1
    best = 0
    for line in body.splitlines():
        m = re.match(r"^\s*(\d+)[.、)]\s+", line)
        if m:
            n = int(m.group(1))
            if n == expected:
                seq += 1
                expected += 1
            elif n == 1:
                seq = 1
                expected = 2
            else:
                seq = 0
                expected = 1
            best = max(best, seq)
        elif line.strip() == "":
            continue
        else:
            if seq and line.lstrip().startswith(("#", "|", "```", "-", "*")):
                seq = 0
                expected = 1
    return best




def topic_tags(title, body, tags_l=None):
    text = (title or "") + "\n" + (body or "")[:16000]
    tags = []
    if re.search(r"GPIO|引脚|排针|上拉|下拉|开漏", text, re.I):
        tags.append("topic/gpio")
    if re.search(r"中断|EXTI|GPIOTE|NVIC|ISR|中断向量|事件路由", text, re.I):
        tags.append("topic/interrupt")
    if re.search(r"定时|PWM|TIM\b|GPTimer|计数器|看门狗|RTC|输入捕获|编码器", text, re.I):
        tags.append("topic/timer")
    if re.search(r"I2C|I²C|TWI|SMBus|\bWire\b", text, re.I):
        tags.append("topic/i2c")
    if re.search(r"\bSPI\b|QSPI|OSPI|四线\s*SPI|CPOL|CPHA", text, re.I):
        tags.append("topic/spi")
    if re.search(r"\bUART\b|USART|串口|RS-?232|RS-?485|Modbus", text, re.I):
        tags.append("topic/uart")
    if re.search(r"\bCAN\b|CAN[ -]?FD|TWAI|FDCAN|SocketCAN", text, re.I):
        tags.append("topic/can")
    if re.search(r"ADC|SARADC|SAADC|模拟输入|模拟采样|参考电压|基准源|VREF|采样保持|DAC|分压采样|校准", text, re.I):
        tags.append("topic/adc")
    if re.search(r"PWM|LEDC|MCPWM|占空比|死区|HRTIM|TIM1|TIM8|舵机|脉冲宽度", text, re.I):
        tags.append("topic/pwm")
    if re.search(r"电源|LDO|Buck|Boost|稳压|纹波|DC-?DC|PMIC|去耦|上电时序|供电|负载瞬态", text, re.I):
        tags.append("topic/power")
    if re.search(r"电机|BLDC|步进|H\s*桥|MOSFET|栅极驱动|编码器|FOC|SVPWM|伺服|无刷|有刷|续流", text, re.I):
        tags.append("topic/motor")
    if re.search(r"电池|BMS|锂电|锂离子|锂聚合物|磷酸铁锂|充电|电量计|库仑|均衡|充放电", text, re.I):
        tags.append("topic/battery")
    tl = text.lower()
    if any(k in tl for k in ("wi-fi", "wifi", "802.11", "wlan", "esp-now", "配网", "wpa_supplicant")):
        tags.append("topic/wifi")
    if any(k in tl for k in ("ble", "bluetooth", "蓝牙", "gatt", "gap", "广播", "连接间隔", "bluez")):
        tags.append("topic/ble")
    if any(k in tl for k in ("以太网", "ethernet", "rmii", "mii", "rj45", "phy", "lwip", "w5500", "cyw43439")):
        tags.append("topic/ethernet")
    if any(k in tl for k in ("thread", "zigbee", "802.15.4", "matter", "边界路由器", "协调器")):
        tags.append("topic/thread")
    if any(k in tl for k in ("lorawan", "lora", "sx1276", "sx126", "otaa", "abp")):
        tags.append("topic/lorawan")
    if any(k in tl for k in ("mqtt", "coap", "websocket", "http")):
        tags.append("topic/mqtt")
    if any(k in tl for k in ("tls", "mtls", "证书", "双向认证", "ssl", "dtls")):
        tags.append("topic/tls")
    if any(k in tl for k in ("tcp/udp", "tcp", "udp", "ip 分片", "socket", "网络协议", "协议栈", "抓包", "wireshark", "tcpdump", "iperf", "nat", "dhcp", "dns")):
        tags.append("topic/network")
    if re.search(r"\bRTOS\b|FreeRTOS|Zephyr|Embassy|RTIC|RT-Thread|实时操作系统|任务调度|调度器|上下文切换|Tickless|任务通知|事件组|信号量|互斥量", text, re.I):
        tags.append("topic/rtos")
    if re.search(r"中断优先级|优先级分组|抢占优先级|子优先级|NVIC|中断嵌套|BASEPRI|AIRCR|\bIPR\b|中断延迟", text, re.I):
        tags.append("topic/interrupt-priority")
    if re.search(r"时钟树|时钟源|\bPLL\b|\bHSE\b|\bHSI\b|\bRCC\b|SysTick|晶振|时钟频率|RTC|看门狗|\bWDT\b|IWDG|WWDG|\bclock\b", text, re.I):
        tags.append("topic/clock")
    if re.search(r"单元测试|集成测试|属性测试|变异测试|覆盖率|不稳定测试|flaky|回归测试|硬件在环|\bHIL\b|测试夹具|断言|proptest|mutation|cargo test|pytest|测试金字塔|端到端测试|模糊测试", text, re.I):
        tags.append("topic/testing")
    if re.search(r"并发|竞态|原子|内存屏障|自旋锁|\bSMP\b|多线程|Mutex|RwLock|Send|Sync|临界区|无锁|优先级继承|优先级反转|死锁", text, re.I):
        tags.append("topic/concurrency")
    if re.search(r"调度策略|抢占式调度|时间片|就绪队列|\bRMS\b|\bEDF\b|\bWCET\b|周期性任务|优先级调度|\bCFS\b|SCHED_FIFO|SCHED_RR|chrt|PREEMPT_RT", text, re.I):
        tags.append("topic/scheduling")
    if re.search(r"Flash|NOR|NAND|擦除|页写|扇区|XIP|JEDEC|SFDP|SPI Flash|页大小|擦写", text, re.I):
        tags.append("topic/flash")
    if re.search(r"EEPROM|FRAM|NVMC|FDS\b|NVS\b|页写周期|写周期", text, re.I):
        tags.append("topic/eeprom")
    if re.search(r"\bOTA\b|DFU|IAP|MCUboot|固件升级|远程升级|回滚|A/B\s*分区|双分区|UF2|固件签名", text, re.I):
        tags.append("topic/ota")
    if re.search(r"分区表|partition|链接脚本|存储器映射|选项字节|偏移地址|地址映射", text, re.I):
        tags.append("topic/partition")
    if re.search(r"文件系统|LittleFS|FATFS|FAT\b|SPIFFS|UBI\b|UBIFS|ext4|fsync|挂载|日志文件系统|磨损均衡|坏块", text, re.I):
        tags.append("topic/filesystem")
    for t in (tags_l or []):
        tl = str(t).lower()
        if tl.startswith("topic/") and tl not in tags:
            tags.append(tl)
    return sorted(set(tags))


def make_entry(docs_root, rel, branch, extra):
    abs_path = os.path.join(docs_root, rel)
    with open(abs_path, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    fm, body = parse_frontmatter(text)
    doc_id = rel[: -len(os.path.splitext(rel)[1])]
    tags = fm.get("tags") or []
    if isinstance(tags, str):
        tags = [tags]
    tags = [str(t) for t in tags]
    title = str(fm.get("title") or heading_title(body) or os.path.basename(rel))
    description = str(fm.get("description") or "")
    cjk = len(CJK_RE.findall(body))
    body_sha = hashlib.sha256(body.encode("utf-8")).hexdigest()
    code_blocks = len(re.findall(r"(?m)^```", body)) // 2
    entry = {
        "path": f"docs/{rel}", "rel_path": rel, "doc_id": doc_id,
        "route": route_for(doc_id, fm.get("slug")), "title": title,
        "description": description[:300], "branch": branch, "tags": tags,
        "category": fm.get("category"), "round": str(fm.get("round") or ""),
        "updated": str(fm.get("updated") or ""), "cjk_chars": cjk,
        "code_blocks": code_blocks, "body_sha256": body_sha, "is_nav_index": False,
    }
    for k in ("deepened_in", "previous_deepened_in", "previous_round", "platform", "sheet_type", "series",
              "chapter", "section", "verified_at", "edition", "toolchain", "applies_to", "case_env",
              "measured_at", "measurement_kind", "values_source", "bench_review", "bench_id", "deepened_batch",
              "deepened_from", "generator_profile", "object_platform", "capability_aspect", "source_platform"):
        if fm.get(k) is not None:
            v = fm.get(k)
            entry[k] = v.isoformat() if hasattr(v, "isoformat") else str(v)
    entry.update(extra)
    return entry, fm, body


def batch_from_dir(top):
    m = re.match(r"r0[1234567]-(hw|sw|cr|ch|rf|qs)-?(\d+)", top)
    if m:
        return f"{m.group(1).upper()}-{int(m.group(2)):02d}"
    return None


def batch_from_tags(tags, col):
    prefix = A_PREFIX[col].lower()
    found = []
    for t in tags:
        tl = str(t).lower()
        m = re.match(rf"^{prefix}-?(\d+)$", tl)
        if m:
            found.append(f"{prefix.upper()}-{int(m.group(1)):02d}")
    return found[-1] if found else "INPLACE"


def collect_a(docs_root):
    entries = []
    for col in A_COLUMNS:
        col_root = os.path.join(docs_root, col)
        if not os.path.isdir(col_root):
            continue
        for dp, dns, fns in os.walk(col_root):
            dns[:] = sorted(d for d in dns if not d.startswith("."))
            for f in sorted(fns):
                if f.startswith(".") or not EXT_RE.search(f):
                    continue
                rel = os.path.relpath(os.path.join(dp, f), docs_root).replace(os.sep, "/")
                if rel.startswith(("software/rust/", "software/rust-embedded/")):
                    continue
                parts = rel.split("/")
                top = parts[1] if len(parts) > 2 else ""
                absf = os.path.join(docs_root, rel)
                with open(absf, encoding="utf-8", errors="replace") as fh:
                    text = fh.read()
                fm, body = parse_frontmatter(text)
                tags = fm.get("tags") or []
                if isinstance(tags, str):
                    tags = [tags]
                tags = [str(t) for t in tags]
                tags_l = [t.lower() for t in tags]
                fm_round = str(fm.get("round") or "").upper()
                di = str(fm.get("deepened_in") or "")
                pdi = str(fm.get("previous_deepened_in") or "")
                pr = str(fm.get("previous_round") or "").upper()
                db = str(fm.get("deepened_batch") or "").upper()
                in_dir = {r: top.startswith(f"{r.lower()}-") for r in ROUNDS}
                in_r = {}
                for r in ROUNDS:
                    in_r[r] = (in_dir[r] or fm_round == r or f"round/{r.lower()}" in tags_l
                               or r in di or r in pdi or pr == r)
                rounds = [r for r in ROUNDS if in_r[r]]
                if not rounds:
                    continue
                primary = rounds[-1]
                modes, kinds, points, sub_map = {}, {}, {}, {}
                for r in rounds:
                    if in_dir[r]:
                        modes[r] = "extra_deepen" if top.endswith("-deepen") else "new"
                    else:
                        modes[r] = "inplace"
                    kinds[r] = "new" if modes[r] == "new" else "deepen"
                    points[r] = count_points_a(body, r, primary)
                    b = batch_from_dir(top) if in_dir[r] else None
                    if not b and r == primary and db:
                        b = db
                    if not b:
                        b = batch_from_tags(tags, col)
                    sub_map[r] = b
                extra = {
                    "column": col, "kind": kinds[primary], "mode": modes[primary],
                    "subbatch": sub_map[primary], "rounds": rounds,
                    "round_modes": modes, "round_kinds": kinds,
                    "round_points": points, "round_subbatches": sub_map,
                    "points": points[primary], "points_by_round": points,
                    "topic_tags": topic_tags(str(fm.get("title") or heading_title(body)), body, tags_l),
                    "title": str(fm.get("title") or heading_title(body) or os.path.basename(rel)),
                }
                entry = make_entry(docs_root, rel, "A", extra)[0]
                if os.path.basename(rel).startswith("_"):
                    entry["site_build_included"] = False
                    entry["exclusion_reason"] = "Docusaurus docs 插件默认 GlobExcludeDefault 忽略 **/_*.{md,mdx}；保留不公开"
                else:
                    entry["site_build_included"] = True
                entries.append(entry)
    return entries


def collect_rust(docs_root):
    root = os.path.join(docs_root, "software", "rust")
    content, nav_pages = [], []
    if not os.path.isdir(root):
        return content, nav_pages
    chapter_map = {slug: (f"C{i+1:02d}", title) for i, (slug, title) in enumerate(RUST_CHAPTERS)}
    topic_map = {slug: (title, rnd, tid) for slug, title, rnd, tid in RUST_TOPICS}
    for rel in list_md(docs_root, "software/rust"):
        sub = rel[len("software/rust/"):]
        parts = sub.split("/")
        top = parts[0]
        is_index = len(parts) == 1 or parts[-1].startswith("index.")
        base = os.path.basename(rel)
        round_id = "R01"
        if base.startswith("r07-") or top.startswith("r07-"):
            round_id = "R07"
        elif base.startswith("r06-") or top.startswith("r06-"):
            round_id = "R06"
        elif base.startswith("r05-") or top.startswith("r05-"):
            round_id = "R05"
        elif base.startswith("r04-") or top.startswith("r04-"):
            round_id = "R04"
        elif base.startswith("r03-") or top.startswith("r03-"):
            round_id = "R03"
        elif base.startswith("r02-") or top.startswith("r02-"):
            round_id = "R02"
        text = open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read()
        fm = parse_frontmatter(text)[0]
        fr = str(fm.get("round") or "").upper()
        if fr in ROUNDS:
            round_id = fr
        if top in chapter_map:
            cid, ctitle = chapter_map[top]
            extra = {"column": "software/rust", "chapter": cid, "chapter_title": ctitle,
                     "kind": "nav_index" if is_index else "content", "rounds": [round_id], "round": round_id}
        elif top in topic_map:
            title, rnd, tid = topic_map[top]
            extra = {"column": "software/rust", "chapter": tid, "topic_round": rnd,
                     "kind": "nav_index" if is_index else "content", "rounds": [round_id], "round": round_id}
        else:
            extra = {"column": "software/rust", "chapter": "OTHER", "kind": "nav_index" if is_index else "content",
                     "rounds": [round_id], "round": round_id}
        entry, fm2, body = make_entry(docs_root, rel, "B", extra)
        entry["points"] = 0 if is_index else count_points("B", body)
        entry["round_points"] = {round_id: entry["points"]}
        entry["points_by_round"] = {round_id: entry["points"]}
        entry["round_modes"] = {round_id: "new"}
        entry["round_kinds"] = {round_id: "new"}
        entry["topic_tags"] = topic_tags(entry["title"], body, [str(t).lower() for t in (fm.get("tags") or [])])
        if is_index:
            entry["is_nav_index"] = True
            nav_pages.append(entry)
        else:
            content.append(entry)
    return content, nav_pages


def collect_platforms(docs_root):
    root = os.path.join(docs_root, "cheatsheets", "platforms")
    sheets, nav_pages = [], []
    if not os.path.isdir(root):
        return sheets, nav_pages
    for rel in list_md(docs_root, "cheatsheets/platforms"):
        sub = rel[len("cheatsheets/platforms/"):]
        parts = sub.split("/")
        platform = parts[0] if len(parts) > 1 else "root"
        base = os.path.basename(rel)
        is_index = base.startswith("index.")
        text = open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read()
        fm0 = parse_frontmatter(text)[0]
        fr = str(fm0.get("round") or "").upper()
        if fr in ROUNDS:
            round_id = fr
        elif base.startswith("r07-"):
            round_id = "R07"
        elif base.startswith("r06-"):
            round_id = "R06"
        elif base.startswith("r04-"):
            round_id = "R04"
        elif base.startswith("r03-"):
            round_id = "R03"
        elif base.startswith("r02-"):
            round_id = "R02"
        else:
            round_id = "R01"
        extra = {"column": "cheatsheets/platforms", "platform": platform,
                 "kind": "nav_index" if is_index else "sheet", "rounds": [round_id], "round": round_id}
        entry, fm, body = make_entry(docs_root, rel, "C", extra)
        entry["points"] = 0 if is_index else count_points("C", body)
        entry["round_points"] = {round_id: entry["points"]}
        entry["points_by_round"] = {round_id: entry["points"]}
        entry["round_modes"] = {round_id: "new"}
        entry["round_kinds"] = {round_id: "new"}
        tags = fm.get("tags") or []
        if isinstance(tags, str):
            tags = [tags]
        tags_l = [str(t).lower() for t in tags]
        entry["topic_tags"] = topic_tags(entry["title"], body, tags_l)
        if is_index:
            entry["is_nav_index"] = True
            nav_pages.append(entry)
        else:
            sheets.append(entry)
    return sheets, nav_pages


def _d_round_section(body, r, primary):
    marks = [(m.start(), m.group(1).upper()) for m in re.finditer(r"(?m)^##\s*第\s*2\s*层\s*(R0[1234567])", body)]
    by_r = {rr: i for i, rr in marks}
    if r in by_r:
        start = by_r[r]
        later = [i for i, rr in marks if i > start]
        end = min(later) if later else len(body)
        return body[start:end]
    if not marks:
        return body
    if r == primary:
        return body
    if r < marks[0][1]:
        return body[:marks[0][0]]
    return body


def collect_ai(docs_root):
    root = os.path.join(docs_root, "ai-coding")
    entries = []
    if not os.path.isdir(root):
        return entries
    for rel in list_md(docs_root, "ai-coding"):
        sub = rel[len("ai-coding/"):]
        parts = sub.split("/")
        base = os.path.basename(rel)
        text = open(os.path.join(docs_root, rel), encoding="utf-8", errors="replace").read()
        fm0, body = parse_frontmatter(text)
        tags = fm0.get("tags") or []
        if isinstance(tags, str):
            tags = [tags]
        tags_l = [str(t).lower() for t in tags]
        fm_round = str(fm0.get("round") or "").upper()
        di = str(fm0.get("deepened_in") or "")
        pdi = str(fm0.get("previous_deepened_in") or "")
        pr = str(fm0.get("previous_round") or "").upper()
        rounds = []
        for r in ROUNDS:
            rl = r.lower()
            hit = (base.startswith(f"{rl}-") or f"round/{rl}" in tags_l or fm_round == r
                   or bool(fm0.get(f"deepened_in_{rl}")) or r in di or f"第2层{r}" in str(fm0.get("deepened_in") or "") or r in pdi or pr == r)
            if hit:
                rounds.append(r)
        if not rounds:
            # 既有核心页未标轮次时归入 R01（保留历史口径）
            if len(parts) == 1 or base.startswith("r01-") or "round/r01" in tags_l:
                rounds = ["R01"]
            else:
                continue
        primary = rounds[-1]
        modes, kinds, points = {}, {}, {}
        for r in rounds:
            rl = r.lower()
            if base.startswith(f"{rl}-"):
                if base.startswith(f"{rl}-deepen-"):
                    modes[r], kinds[r] = "extra_deepen", "deepen"
                else:
                    modes[r], kinds[r] = "new", "new"
            else:
                modes[r], kinds[r] = "inplace", "deepen"
            seg = _d_round_section(body, r, primary)
            if r == "R01":
                points[r] = count_points("D", seg)
            else:
                points[r] = count_points_d_new(seg)
        if len(parts) == 1:
            doc_id = rel[: -len(os.path.splitext(rel)[1])]
            module = {"ai-coding/index": "D01", "ai-coding/prompting": "D02",
                      "ai-coding/workflow": "D04", "ai-coding/pitfalls": "D20"}.get(doc_id, "D02")
            module_dir = "top"
        else:
            module_dir = parts[0]
            m = re.match(r"d(\d{2})", module_dir)
            module = f"D{int(m.group(1)):02d}" if m else "D00"
        extra = {"column": "ai-coding", "module": module, "module_dir": module_dir,
                 "kind": kinds[primary], "mode": modes[primary], "rounds": rounds, "round": primary,
                 "round_modes": modes, "round_kinds": kinds, "points": points[primary],
                 "round_points": points, "points_by_round": points}
        entry, fm, body2 = make_entry(docs_root, rel, "D", extra)
        entry["topic_tags"] = topic_tags(entry["title"], body2, tags_l)
        entries.append(entry)
    return entries


def stats_for_round(entries, round_id):
    es = [e for e in entries if round_id in e.get("rounds", [e.get("round")])]
    def mode_of(e):
        rd = e.get("rounds", [])
        if round_id in e.get("round_modes", {}):
            return e["round_modes"][round_id]
        if round_id == e.get("round") and e.get("kind") == "new":
            return "new"
        return e.get("mode") or e.get("kind") or "new"
    return {
        "count": len(es),
        "new": sum(1 for e in es if mode_of(e) == "new"),
        "deepen": sum(1 for e in es if mode_of(e) != "new"),
        "inplace": sum(1 for e in es if mode_of(e) == "inplace"),
        "extra_deepen": sum(1 for e in es if mode_of(e) == "extra_deepen"),
        "points": sum(int(e.get("round_points", {}).get(round_id, e.get("points") if round_id == e.get("round") else 0) or 0) for e in es),
        "cjk_chars": sum(int(e.get("cjk_chars") or 0) for e in es),
        "min_cjk_chars": min((int(e.get("cjk_chars") or 0) for e in es), default=0),
    }


def snapshot_nine_subjects(docs_root):
    files = []
    for rel_dir in ["subjects"] + [f"cheatsheets/{d}" for d in NINE_CHEATSHEET_DIRS]:
        base = os.path.join(docs_root, rel_dir)
        if not os.path.isdir(base):
            continue
        for dp, dns, fns in os.walk(base):
            dns.sort()
            for f in sorted(fns):
                absf = os.path.join(dp, f)
                rel = os.path.relpath(absf, docs_root).replace(os.sep, "/")
                st = os.stat(absf)
                files.append({"path": rel, "size": st.st_size, "mtime": int(st.st_mtime),
                              "sha256": hashlib.sha256(open(absf, "rb").read()).hexdigest()})
    idx = os.path.join(docs_root, "cheatsheets", "index.md")
    if os.path.isfile(idx):
        st = os.stat(idx)
        files.append({"path": "cheatsheets/index.md", "size": st.st_size, "mtime": int(st.st_mtime),
                      "sha256": hashlib.sha256(open(idx, "rb").read()).hexdigest()})
    files.sort(key=lambda x: x["path"])
    tree_hash = hashlib.sha256("\n".join(f"{x['path']}:{x['sha256']}" for x in files).encode("utf-8")).hexdigest()
    return {"file_count": len(files), "tree_sha256": tree_hash, "max_mtime": max((x["mtime"] for x in files), default=0), "files": files}


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1)
    return os.path.getsize(path)


def first_doc_route(entries, prefix):
    for e in sorted(entries, key=lambda x: x["rel_path"]):
        if e["rel_path"].startswith(prefix):
            return e["route"]
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default="/opt/study-wiki/app/docs")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    t0 = time.time()
    docs_root = os.path.abspath(args.docs)
    out_dir = os.path.abspath(args.out)
    os.makedirs(out_dir, exist_ok=True)

    a_entries = collect_a(docs_root)
    rust_entries, rust_nav = collect_rust(docs_root)
    platform_entries, platform_nav = collect_platforms(docs_root)
    ai_entries = collect_ai(docs_root)

    shards = {
        "hardware": [e for e in a_entries if e["column"] == "hardware"],
        "software": [e for e in a_entries if e["column"] == "software"],
        "course": [e for e in a_entries if e["column"] == "course"],
        "chips": [e for e in a_entries if e["column"] == "chips"],
        "reference": [e for e in a_entries if e["column"] == "reference"],
        "quickstart": [e for e in a_entries if e["column"] == "quickstart"],
        "rust": rust_entries + rust_nav,
        "ai-coding": ai_entries,
        "platforms": platform_entries + platform_nav,
    }
    all_content = a_entries + rust_entries + ai_entries + platform_entries
    for e in all_content:
        tags = list(e.get("tags", []))
        low = {str(t).lower() for t in tags}
        btag = f"branch/{e['branch'].lower()}"
        if btag not in tags:
            tags.append(btag)
        for r in e.get("rounds", [e.get("round")]):
            rt = f"round/{r.lower()}"
            if rt not in {str(t).lower() for t in tags}:
                tags.append(rt)
        for tt in e.get("topic_tags", []):
            if tt not in tags:
                tags.append(tt)
        e["tags"] = tags
        e["branch_tag"] = btag
        e["round_tags"] = [f"round/{r.lower()}" for r in e.get("rounds", [e.get("round")])]
        e["topic_tags"] = sorted(set(e.get("topic_tags", []) + [str(t) for t in tags if str(t).startswith("topic/")]))
    tag_counts = Counter()
    for e in all_content:
        for t in e.get("tags", []):
            tag_counts[t] += 1

    shard_meta = {}
    shard_dir = os.path.join(out_dir, "entries")
    os.makedirs(shard_dir, exist_ok=True)
    for name, items in shards.items():
        fpath = os.path.join(shard_dir, f"{name}.json")
        size = write_json(fpath, {"schema_version": SCHEMA_VERSION, "round": ROUND, "column": name, "count": len(items), "entries": items})
        shard_meta[name] = {"file": f"entries/{name}.json", "count": len(items), "bytes": size}

    path_c = Counter(e["path"] for e in all_content)
    docid_c = Counter(e["doc_id"] for e in all_content)
    title_c = Counter(e["title"] for e in all_content)
    sha_c = Counter(e["body_sha256"] for e in all_content)
    dup_paths = [k for k, v in path_c.items() if v > 1]
    dup_docids = [k for k, v in docid_c.items() if v > 1]
    dup_titles = [k for k, v in title_c.items() if v > 1]
    dup_shas = [k for k, v in sha_c.items() if v > 1]
    empty_shell = [e["path"] for e in all_content if int(e.get("cjk_chars") or 0) < 200]
    token_bad = [e["path"] for e in all_content if int(e.get("cjk_chars") or 0) >= 200 and re.search(r"\bTODO\b|待补充|待填写|占位页|placeholder\s+page", e["title"], re.I)]

    a_by_col = {}
    for col in A_COLUMNS:
        col_entries = [e for e in a_entries if e["column"] == col]
        batches = {}
        for round_id in ROUNDS:
            bmap = defaultdict(list)
            for e in col_entries:
                if round_id not in e.get("rounds", []):
                    continue
                sid = e.get("round_subbatches", {}).get(round_id) or e.get("subbatch") or "INPLACE"
                bmap[sid].append(e)
            blist = []
            for b in sorted(bmap):
                es = bmap[b]
                blist.append({
                    "id": b, "label": (A_BATCH_LABELS_R07 if round_id == "R07" else (A_BATCH_LABELS_R06 if round_id == "R06" else (A_BATCH_LABELS_R05 if round_id == "R05" else (A_BATCH_LABELS_R04 if round_id == "R04" else A_BATCH_LABELS_R03)))).get(b, b if b != "INPLACE" else "原位深化"),
                    "count": len(es),
                    "new": sum(1 for e in es if e.get("round_modes", {}).get(round_id) == "new"),
                    "deepen": sum(1 for e in es if e.get("round_modes", {}).get(round_id) != "new"),
                    "inplace": sum(1 for e in es if e.get("round_modes", {}).get(round_id) == "inplace"),
                    "extra_deepen": sum(1 for e in es if e.get("round_modes", {}).get(round_id) == "extra_deepen"),
                    "points": sum(int(e.get("round_points", {}).get(round_id, 0) or 0) for e in es),
                    "first_doc": es[0]["rel_path"] if es else None,
                })
            batches[round_id] = blist
        label = {"hardware": "硬件开发", "software": "软件编程", "course": "完整教程", "chips": "其他芯片", "reference": "速查表", "quickstart": "快速上手"}[col]
        cumulative_points = sum(int(e.get("points") or 0) for e in col_entries)
        a_by_col[col] = {
            "label": label, "planned": A_PLAN[col], "home": f"docs/{col}/index.mdx",
            "shard": shard_meta[col]["file"], "count": len(col_entries),
            "r01": stats_for_round(col_entries, "R01"), "r02": stats_for_round(col_entries, "R02"),
            "r03": stats_for_round(col_entries, "R03"),
            "r04": stats_for_round(col_entries, "R04"),
            "r05": stats_for_round(col_entries, "R05"),
            "r06": stats_for_round(col_entries, "R06"),
            "r07": stats_for_round(col_entries, "R07"),
            "cumulative": {
                "count": len(col_entries),
                "new": sum(1 for e in col_entries if e.get("mode") == "new" or e.get("kind") == "new"),
                "deepen": sum(1 for e in col_entries if "deepen" in str(e.get("mode", "")) or "deepen" in str(e.get("kind", ""))),
                "points": cumulative_points,
                "cjk_chars": sum(int(e.get("cjk_chars") or 0) for e in col_entries),
                "min_cjk_chars": min((int(e.get("cjk_chars") or 0) for e in col_entries), default=0),
            },
            "r01_batches": batches["R01"], "r02_batches": batches["R02"], "r03_batches": batches["R03"],
            "r04_batches": batches["R04"], "r05_batches": batches["R05"], "r06_batches": batches["R06"],
            "r07_batches": batches["R07"],
            "first_r03_batch_doc": next((b["first_doc"] for b in batches["R03"] if b["first_doc"]), None),
            "first_r04_batch_doc": next((b["first_doc"] for b in batches["R04"] if b["first_doc"]), None),
            "first_r05_batch_doc": next((b["first_doc"] for b in batches["R05"] if b["first_doc"]), None),
            "first_r06_batch_doc": next((b["first_doc"] for b in batches["R06"] if b["first_doc"]), None),
            "first_r07_batch_doc": next((b["first_doc"] for b in batches["R07"] if b["first_doc"]), None),
        }

    rust_by_ch = defaultdict(list)
    for e in rust_entries:
        rust_by_ch[e["chapter"]].append(e)
    rust_chapters = []
    for slug, label in RUST_CHAPTERS:
        cid = label.split(" ")[0]
        es = sorted(rust_by_ch.get(cid, []), key=lambda x: x["rel_path"])
        rust_chapters.append({
            "id": cid, "title": label, "dir": slug, "index": f"software/rust/{slug}/index.mdx",
            "section_count": len(es),
            "r01_count": sum(1 for e in es if "R01" in e.get("rounds", [e["round"]])),
            "r02_count": sum(1 for e in es if "R02" in e.get("rounds", [e["round"]])),
            "r03_count": sum(1 for e in es if "R03" in e.get("rounds", [e["round"]])),
            "r04_count": sum(1 for e in es if "R04" in e.get("rounds", [e["round"]])),
            "r05_count": sum(1 for e in es if "R05" in e.get("rounds", [e["round"]])),
            "r06_count": sum(1 for e in es if "R06" in e.get("rounds", [e["round"]])),
            "r07_count": sum(1 for e in es if "R07" in e.get("rounds", [e["round"]])),
            "points": sum(int(e.get("points") or 0) for e in es),
            "first_doc": es[0]["rel_path"] if es else None,
        })
    rust_topics = []
    for slug, label, rnd, tid in RUST_TOPICS:
        es = sorted([e for e in rust_by_ch.get(tid, []) if e["rel_path"].startswith(f"software/rust/{slug}/")], key=lambda x: x["rel_path"])
        rust_topics.append({
            "id": tid, "title": label, "dir": slug, "round": rnd,
            "index": f"software/rust/{slug}/index.mdx", "section_count": len(es),
            "points": sum(int(e.get("points") or 0) for e in es),
            "first_doc": es[0]["rel_path"] if es else None,
        })
    rust_tree = {
        "planned": 820, "home": "docs/software/rust/index.mdx",
        "content_count": len(rust_entries), "nav_index_count": len(rust_nav),
        "r01": stats_for_round(rust_entries, "R01"), "r02": stats_for_round(rust_entries, "R02"),
        "r03": stats_for_round(rust_entries, "R03"),
        "r04": stats_for_round(rust_entries, "R04"),
        "r05": stats_for_round(rust_entries, "R05"),
        "r06": stats_for_round(rust_entries, "R06"),
        "r07": stats_for_round(rust_entries, "R07"),
        "stats": {"count": len(rust_entries), "points": sum(int(e.get("points") or 0) for e in rust_entries),
                  "min_cjk_chars": min((int(e.get("cjk_chars") or 0) for e in rust_entries), default=0),
                  "cjk_chars": sum(int(e.get("cjk_chars") or 0) for e in rust_entries)},
        "chapters": rust_chapters, "topics": rust_topics,
    }

    c_by_platform = defaultdict(list)
    for e in platform_entries:
        c_by_platform[e["platform"]].append(e)
    platform_groups = []
    for slug, label in PLATFORMS:
        es = sorted(c_by_platform.get(slug, []), key=lambda x: x["rel_path"])
        r01 = [e for e in es if "R01" in e.get("rounds", [e["round"]])]
        r02 = [e for e in es if "R02" in e.get("rounds", [e["round"]])]
        r03 = [e for e in es if "R03" in e.get("rounds", [e["round"]])]
        r04 = [e for e in es if "R04" in e.get("rounds", [e["round"]])]
        r05 = [e for e in es if "R05" in e.get("rounds", [e["round"]])]
        r06 = [e for e in es if "R06" in e.get("rounds", [e["round"]])]
        r07 = [e for e in es if "R07" in e.get("rounds", [e["round"]])]
        platform_groups.append({
            "id": slug, "label": label, "planned": 3330 // 9, "planned_r04": PLATFORM_PLAN_R05[slug], "planned_r05": PLATFORM_PLAN_R05[slug], "planned_r06": PLATFORM_PLAN_R06[slug], "planned_r07": PLATFORM_PLAN_R07[slug],
            "count": len(es), "r01_count": len(r01), "r02_count": len(r02), "r03_count": len(r03),
            "r04_count": len(r04), "r05_count": len(r05), "r06_count": len(r06), "r07_count": len(r07),
            "points": sum(int(e.get("points") or 0) for e in es),
            "index": f"cheatsheets/platforms/{slug}/index.md",
            "first_doc": es[0]["rel_path"] if es else None,
            "first_r03_doc": next((e["rel_path"] for e in r03), None),
            "first_r04_doc": next((e["rel_path"] for e in r04), None),
            "first_r05_doc": next((e["rel_path"] for e in r05), None),
            "first_r06_doc": next((e["rel_path"] for e in r06), None),
            "first_r07_doc": next((e["rel_path"] for e in r07), None),
            "sheet_types": dict(Counter(str(e.get("sheet_type") or "") for e in es)),
            "sheet_types_r03": dict(Counter(str(e.get("sheet_type") or "") for e in r03)),
            "sheet_types_r04": dict(Counter(str(e.get("sheet_type") or "") for e in r04)),
            "sheet_types_r05": dict(Counter(str(e.get("sheet_type") or "") for e in r05)),
            "sheet_types_r06": dict(Counter(str(e.get("sheet_type") or "") for e in r06)),
            "sheet_types_r07": dict(Counter(str(e.get("sheet_type") or "") for e in r07)),
        })
    platforms_tree = {
        "present": bool(platform_entries), "status": "ready" if platform_entries else "pending",
        "planned": 3330, "home": "docs/cheatsheets/platforms/index.md",
        "sheet_count": len(platform_entries), "nav_index_count": len(platform_nav),
        "r01": stats_for_round(platform_entries, "R01"), "r02": stats_for_round(platform_entries, "R02"),
        "r03": stats_for_round(platform_entries, "R03"),
        "r04": stats_for_round(platform_entries, "R04"),
        "r05": stats_for_round(platform_entries, "R05"),
        "r06": stats_for_round(platform_entries, "R06"),
        "r07": stats_for_round(platform_entries, "R07"),
        "stats": {"count": len(platform_entries), "points": sum(int(e.get("points") or 0) for e in platform_entries)},
        "groups": platform_groups,
    }

    ai_by_mod = defaultdict(list)
    for e in ai_entries:
        ai_by_mod[e["module"]].append(e)
    ai_modules = []
    for prefix, label, dirname in AI_MODULES:
        mid = prefix.upper()
        es = sorted(ai_by_mod.get(mid, []), key=lambda x: x["rel_path"])
        ai_modules.append({
            "id": mid, "label": label, "dir": dirname,
            "planned": AI_PLAN_R07.get(mid, 15), "planned_r07": AI_PLAN_R07.get(mid, 15), "planned_r06": AI_PLAN_R06.get(mid, 20), "planned_r05": AI_PLAN_R05.get(mid, 25), "planned_r04": AI_PLAN_R04.get(mid, 25), "planned_r03": AI_PLAN_R03.get(mid, 20),
            "count": len(es),
            "r01_count": sum(1 for e in es if "R01" in e.get("rounds", [e["round"]])),
            "r02_count": sum(1 for e in es if "R02" in e.get("rounds", [e["round"]])),
            "r03_count": sum(1 for e in es if "R03" in e.get("rounds", [e["round"]])),
            "r04_count": sum(1 for e in es if "R04" in e.get("rounds", [e["round"]])),
            "r05_count": sum(1 for e in es if "R05" in e.get("rounds", [e["round"]])),
            "r06_count": sum(1 for e in es if "R06" in e.get("rounds", [e["round"]])),
            "r07_count": sum(1 for e in es if "R07" in e.get("rounds", [e["round"]])),
            "new": sum(1 for e in es if e.get("kind") == "new"),
            "deepen": sum(1 for e in es if e.get("kind") == "deepen"),
            "points": sum(int(e.get("points") or 0) for e in es),
            "first_doc": es[0]["rel_path"] if es else None,
        })
    ai_tree = {
        "planned": 820, "present": bool(ai_entries), "status": "ready" if ai_entries else "pending",
        "home": "docs/ai-coding/index.mdx",
        "r01": stats_for_round(ai_entries, "R01"), "r02": stats_for_round(ai_entries, "R02"),
        "r03": stats_for_round(ai_entries, "R03"),
        "r04": stats_for_round(ai_entries, "R04"),
        "r05": stats_for_round(ai_entries, "R05"),
        "r06": stats_for_round(ai_entries, "R06"),
        "r07": stats_for_round(ai_entries, "R07"),
        "stats": {"count": len(ai_entries), "points": sum(int(e.get("points") or 0) for e in ai_entries),
                  "min_cjk_chars": min((int(e.get("cjk_chars") or 0) for e in ai_entries), default=0)},
        "modules": ai_modules, "existing_pages": ["index.mdx", "prompting.mdx", "workflow.mdx", "pitfalls.mdx"],
    }

    branch_round_stats = {
        "A": {r: stats_for_round(a_entries, r) for r in ROUNDS},
        "B": {r: stats_for_round(rust_entries, r) for r in ROUNDS},
        "C": {r: stats_for_round(platform_entries, r) for r in ROUNDS},
        "D": {r: stats_for_round(ai_entries, r) for r in ROUNDS},
    }
    round_summary = {}
    for r in ROUNDS:
        counts = {b: branch_round_stats[b][r]["count"] for b in "ABCD"}
        pts = {b: branch_round_stats[b][r]["points"] for b in "ABCD"}
        round_summary[r] = {
            "A": counts["A"], "B": counts["B"], "C": counts["C"], "D": counts["D"],
            "content_units": sum(counts.values()), "points": sum(pts.values()),
            "cheatsheets": counts["C"], "long_form_pages": counts["A"] + counts["B"] + counts["D"],
            "branch_points": pts,
        }
    content_units = len(all_content)
    build_excluded = [e["path"] for e in all_content if e.get("site_build_included") is False]
    total_points_unique = sum(int(e.get("points") or 0) for e in all_content)
    site_total_docs = len(list_md(docs_root))
    total_md_on_disk = 0
    for dp, dns, fns in os.walk(docs_root):
        dns[:] = [d for d in dns if not d.startswith(".")]
        total_md_on_disk += sum(1 for f in fns if EXT_RE.search(f))

    nine = snapshot_nine_subjects(docs_root)
    baseline_path = os.path.join(out_dir, "nine-subjects-baseline.json")
    baseline = json.load(open(baseline_path, encoding="utf-8")) if os.path.isfile(baseline_path) else None
    if baseline is None:
        write_json(baseline_path, {**nine, "description": "九科目录（docs/subjects/** 与九科速查表目录）只读基线快照"})
        baseline = nine
    baseline_ok = baseline.get("tree_sha256") == nine["tree_sha256"]
    cutoff = dt.datetime(2026, 12, 16, 0, 0, 0, tzinfo=dt.timezone(dt.timedelta(hours=8))).timestamp()
    nine_mod = sum(1 for x in nine["files"] if x["mtime"] > cutoff)

    gen_seconds = round(time.time() - t0, 2)
    generated_at = now_iso()
    all_topic = ["topic/gpio", "topic/interrupt", "topic/timer", "topic/i2c", "topic/spi", "topic/uart", "topic/can",
                 "topic/adc", "topic/pwm", "topic/power", "topic/motor", "topic/battery",
                 "topic/wifi", "topic/ble", "topic/ethernet", "topic/thread", "topic/lorawan", "topic/mqtt", "topic/tls", "topic/network",
                 "topic/rtos", "topic/interrupt-priority", "topic/clock", "topic/testing", "topic/concurrency", "topic/scheduling",
                 "topic/flash", "topic/eeprom", "topic/ota", "topic/partition", "topic/filesystem"]
    tags_filters = {
        "round": ["round/r01", "round/r02", "round/r03", "round/r04", "round/r05", "round/r06", "round/r07"],
        "branch": ["branch/a", "branch/b", "branch/c", "branch/d"],
        "category": sorted({str(e.get("category") or "") for e in all_content if e.get("category")}),
        "module": sorted({t for t in tag_counts if t.startswith("module/")}),
        "chapter": sorted({t for t in tag_counts if t.startswith("chapter/")}),
        "platform": sorted({t for t in tag_counts if t.startswith("platform/")}),
        "sheet_type": sorted({t for t in tag_counts if t.startswith("sheet-type/") or t.startswith("sheet_type/")}),
        "topic": all_topic,
    }
    quality_summary = {
        "gate_tool": "tools/check_r07_quality.py",
        "fields_in_entries": ["cjk_chars", "body_sha256", "values_source", "deepened_batch", "verified_at",
                               "measurement_kind", "generator_profile", "object_platform", "capability_aspect"],
        "values_source_counts": dict(Counter(str(e.get("values_source") or "") for e in all_content if e.get("values_source"))),
        "measurement_kind_counts": dict(Counter(str(e.get("measurement_kind") or "") for e in all_content if e.get("measurement_kind"))),
        "bench_review_pages": sum(1 for e in all_content if e.get("bench_review") or str(e.get("values_source") or "") == "bench"),
        "entry_count": len(all_content),
        "notes": "5-gram 相似度/骨架聚集/通用模板句/事实密度由 check_r07_quality.py 全量计算并与 R06 基线对比；索引条目保留可核验字段用于筛选与复核",
    }
    index_obj = {
        "schema_version": SCHEMA_VERSION, "generated_by": "tools/gen_r07_index.py",
        "generated_at": generated_at,
        "site": {"url": "https://study.chennet.dpdns.org", "framework": "Docusaurus 3.10.2", "docs_root": "docs", "route_base": "/docs/"},
        "layer": LAYER, "round": ROUND, "theme": THEME,
        "description": "第 2 层 R07 全站结构索引：R01–R07 累计内容页、R07 分轮真实计数、六栏目/Rust/AI/平台导航、存储/文件系统/OTA 标签分面、去重与分片校验；九科只读不计数。",
        "rounds": ROUNDS,
        "counts": {
            "site_total_docs": site_total_docs,
            "site_total_md_files_on_disk": total_md_on_disk,
            "content_units": content_units,
            "content_units_r07_planned": 11690,
            "content_units_r07_actual": round_summary["R07"]["content_units"],
            "content_units_r06_planned": 11690,
            "content_units_r06_actual": round_summary["R06"]["content_units"],
            "content_units_r05_planned": 11690,
            "content_units_r05_actual": round_summary["R05"]["content_units"],
            "content_units_r04_actual": round_summary["R04"]["content_units"],
            "content_units_r03_actual": round_summary["R03"]["content_units"],
            "content_units_r02_actual": round_summary["R02"]["content_units"],
            "content_units_r01_actual": round_summary["R01"]["content_units"],
            "site_build_included_units": content_units - len(build_excluded),
            "site_build_excluded_units": build_excluded,
            "long_form_pages": sum(1 for e in all_content if e["branch"] in ("A", "B", "D")),
            "cheatsheets": len(platform_entries),
            "points_unique": total_points_unique,
            "points_by_round": {r: round_summary[r]["points"] for r in ROUNDS},
            "counts_by_round": round_summary,
        },
        "branches": {
            "A": {"name": "软硬件 wiki 扩充与新写", "planned_r03": 6720, "planned_r04": 6720, "planned_r05": 6720, "planned_r06": 6720, "planned_r07": 6720,
                  "count": len(a_entries), "r01": branch_round_stats["A"]["R01"], "r02": branch_round_stats["A"]["R02"],
                  "r03": branch_round_stats["A"]["R03"], "r04": branch_round_stats["A"]["R04"], "r05": branch_round_stats["A"]["R05"], "r06": branch_round_stats["A"]["R06"], "r07": branch_round_stats["A"]["R07"], "columns": a_by_col, "shard": "entries/<column>.json"},
            "B": {"name": "完整 Rust 教程", "planned_r03": 820, "planned_r04": 820, "planned_r05": 820, "planned_r06": 820, "planned_r07": 820, "count": len(rust_entries),
                  "r01": branch_round_stats["B"]["R01"], "r02": branch_round_stats["B"]["R02"],
                  "r03": branch_round_stats["B"]["R03"], "r04": branch_round_stats["B"]["R04"], "r05": branch_round_stats["B"]["R05"], "r06": branch_round_stats["B"]["R06"], "r07": branch_round_stats["B"]["R07"], "tree": rust_tree},
            "C": {"name": "多平台硬件速查表", "planned_r03": 3330, "planned_r04": 3330, "planned_r05": 3330, "planned_r06": 3330, "planned_r07": 3330, "count": len(platform_entries),
                  "r01": branch_round_stats["C"]["R01"], "r02": branch_round_stats["C"]["R02"],
                  "r03": branch_round_stats["C"]["R03"], "r04": branch_round_stats["C"]["R04"], "r05": branch_round_stats["C"]["R05"], "r06": branch_round_stats["C"]["R06"], "r07": branch_round_stats["C"]["R07"], "tree": platforms_tree},
            "D": {"name": "AI 辅助开发扩充", "planned_r03": 820, "planned_r04": 820, "planned_r05": 820, "planned_r06": 820, "planned_r07": 820, "count": len(ai_entries),
                  "r01": branch_round_stats["D"]["R01"], "r02": branch_round_stats["D"]["R02"],
                  "r03": branch_round_stats["D"]["R03"], "r04": branch_round_stats["D"]["R04"], "r05": branch_round_stats["D"]["R05"], "r06": branch_round_stats["D"]["R06"], "r07": branch_round_stats["D"]["R07"], "tree": ai_tree},
        },
        "by_round": round_summary,
        "tags": {"counts": dict(tag_counts.most_common()), "filters": tags_filters},
        "duplicates": {
            "path": dup_paths[:20], "doc_id": dup_docids[:20], "title": dup_titles[:20],
            "body_sha256_count": len(dup_shas), "body_sha256_sample": dup_shas[:10],
            "empty_shell_count": len(empty_shell), "empty_shell_sample": empty_shell[:20],
            "token_placeholder_count": len(token_bad),
        },
        "entry_shards": shard_meta,
        "quality": quality_summary,
        "nine_subjects": {
            "tree_sha256": nine["tree_sha256"], "file_count": nine["file_count"],
            "baseline_match": baseline_ok, "files_modified_after_r01_start": nine_mod,
        },
        "generation": {"seconds": gen_seconds, "sharding": "9 个分片 entries/<name>.json，按栏目/rust/ai-coding/platforms 懒加载"},
    }

    r03_ref_route = first_doc_route(a_entries, "reference/r03-rf01-bus-index/") or "/docs/reference/"
    r05_ref_route = first_doc_route(a_entries, "reference/r05-rf01-wireless-index/") or "/docs/reference/"
    r06_ref_route = first_doc_route(a_entries, "reference/r06-rf01-rtos-index/") or "/docs/reference/"
    r07_ref_route = first_doc_route(a_entries, "reference/r07-rf01-storage-index/") or "/docs/reference/"
    nav_obj = {
        "schema_version": SCHEMA_VERSION, "generated_by": "tools/gen_r07_index.py",
        "generated_at": generated_at, "round": ROUND, "site": "https://study.chennet.dpdns.org",
        "top_nav": {
            "columns": [{"id": col, "label": a_by_col[col]["label"], "home": f"/docs/{col}/",
                         "r01_count": a_by_col[col]["r01"]["count"], "r02_count": a_by_col[col]["r02"]["count"],
                         "r03_count": a_by_col[col]["r03"]["count"], "r04_count": a_by_col[col]["r04"]["count"], "r05_count": a_by_col[col]["r05"]["count"], "r06_count": a_by_col[col]["r06"]["count"], "r07_count": a_by_col[col]["r07"]["count"],
                         "total_count": a_by_col[col]["count"]} for col in A_COLUMNS],
            "rust": {"label": "Rust 教程", "home": "/docs/software/rust/", "sections": len(rust_entries),
                     "sections_r03": branch_round_stats["B"]["R03"]["count"],
                     "sections_r04": branch_round_stats["B"]["R04"]["count"], "sections_r05": branch_round_stats["B"]["R05"]["count"], "sections_r06": branch_round_stats["B"]["R06"]["count"], "sections_r07": branch_round_stats["B"]["R07"]["count"], "sidebar": "rustTutorialSidebar"},
            "ai": {"label": "AI 辅助开发", "home": "/docs/ai-coding/", "pages": len(ai_entries),
                   "pages_r03": branch_round_stats["D"]["R03"]["count"],
                   "pages_r04": branch_round_stats["D"]["R04"]["count"], "pages_r05": branch_round_stats["D"]["R05"]["count"], "pages_r06": branch_round_stats["D"]["R06"]["count"], "pages_r07": branch_round_stats["D"]["R07"]["count"], "sidebar": "aiSidebar"},
            "platforms": {"label": "多平台硬件速查表", "home": "/docs/cheatsheets/platforms/",
                          "sheets": len(platform_entries), "sheets_r03": branch_round_stats["C"]["R03"]["count"],
                          "sheets_r04": branch_round_stats["C"]["R04"]["count"], "sheets_r05": branch_round_stats["C"]["R05"]["count"], "sheets_r06": branch_round_stats["C"]["R06"]["count"], "sheets_r07": branch_round_stats["C"]["R07"]["count"],
                          "sidebar": "referenceSidebar"},
        },
        "columns": {
            col: {
                "label": a_by_col[col]["label"], "home": f"docs/{col}/index.mdx",
                "sidebar": {"hardware": "hardwareSidebar", "software": "softwareSidebar", "course": "espSidebar",
                            "chips": "othersSidebar", "reference": "referenceSidebar", "quickstart": "espSidebar"}[col],
                "count": a_by_col[col]["count"],
                "r01": a_by_col[col]["r01"], "r02": a_by_col[col]["r02"], "r03": a_by_col[col]["r03"],
                "r04": a_by_col[col]["r04"], "r05": a_by_col[col]["r05"], "r06": a_by_col[col]["r06"], "r07": a_by_col[col]["r07"],
                "r01_batches": a_by_col[col]["r01_batches"], "r02_batches": a_by_col[col]["r02_batches"],
                "r03_batches": a_by_col[col]["r03_batches"], "r04_batches": a_by_col[col]["r04_batches"], "r05_batches": a_by_col[col]["r05_batches"], "r06_batches": a_by_col[col]["r06_batches"], "r07_batches": a_by_col[col]["r07_batches"],
            } for col in A_COLUMNS
        },
        "rust": {
            "home": "docs/software/rust/index.mdx", "sidebar": "rustTutorialSidebar",
            "content_count": len(rust_entries), "nav_index_count": len(rust_nav),
            "r01_count": branch_round_stats["B"]["R01"]["count"], "r02_count": branch_round_stats["B"]["R02"]["count"],
            "r03_count": branch_round_stats["B"]["R03"]["count"], "r04_count": branch_round_stats["B"]["R04"]["count"],
            "r05_count": branch_round_stats["B"]["R05"]["count"], "r06_count": branch_round_stats["B"]["R06"]["count"], "r07_count": branch_round_stats["B"]["R07"]["count"],
            "chapters": rust_chapters, "topics": rust_topics,
        },
        "ai": {
            "home": "docs/ai-coding/index.mdx", "sidebar": "aiSidebar", "status": ai_tree["status"],
            "content_count": len(ai_entries), "r01_count": branch_round_stats["D"]["R01"]["count"],
            "r02_count": branch_round_stats["D"]["R02"]["count"],
            "r03_count": branch_round_stats["D"]["R03"]["count"], "r04_count": branch_round_stats["D"]["R04"]["count"],
            "r05_count": branch_round_stats["D"]["R05"]["count"], "r06_count": branch_round_stats["D"]["R06"]["count"], "r07_count": branch_round_stats["D"]["R07"]["count"],
            "existing_pages": ai_tree["existing_pages"], "modules": ai_modules,
        },
        "platforms": {
            "home": "docs/cheatsheets/platforms/index.md", "sidebar": "referenceSidebar",
            "status": platforms_tree["status"], "sheet_count": len(platform_entries),
            "r01_count": branch_round_stats["C"]["R01"]["count"], "r02_count": branch_round_stats["C"]["R02"]["count"],
            "r03_count": branch_round_stats["C"]["R03"]["count"], "r04_count": branch_round_stats["C"]["R04"]["count"],
            "r05_count": branch_round_stats["C"]["R05"]["count"], "r06_count": branch_round_stats["C"]["R06"]["count"], "r07_count": branch_round_stats["C"]["R07"]["count"],
            "groups": platform_groups, "r05_topic": "Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP",
            "r06_topic": "RTOS / 中断优先级 / 时钟 / 看门狗 / 并发 / 测试",
            "r07_topic": "Flash / EEPROM / OTA / 分区表 / 文件系统",
        },
        "cross_links": {
            "columns": [f"/docs/{c}/" for c in A_COLUMNS], "rust": "/docs/software/rust/",
            "ai": "/docs/ai-coding/", "platforms": "/docs/cheatsheets/platforms/",
            "reference_r03": r03_ref_route, "reference_r04": first_doc_route(a_entries, "reference/r04-rf01-analog-index/") or "/docs/reference/",
            "reference_r05": r05_ref_route, "reference_r06": r06_ref_route, "reference_r07": r07_ref_route,
            "reference_r02": first_doc_route(a_entries, "reference/r02-rf01-gpio-index/") or "/docs/reference/",
            "reference_r01": first_doc_route(a_entries, "reference/r01-rf01-cheatsheet-index/") or "/docs/reference/",
            "search": "/search/",
        },
        "search": {
            "engine": "@easyops-cn/docusaurus-search-local", "language": ["zh", "en"],
            "zh_user_dict": "static/data/zh-user-dict.txt", "index_docs": True, "index_pages": True,
            "docsRouteBasePath": ["docs"], "hashed": True,
        },
        "entry_shards": shard_meta,
    }

    manifest_obj = {
        "schema_version": SCHEMA_VERSION, "name": "study-wiki-site", "generated_by": "tools/gen_r07_index.py",
        "generated_at": generated_at, "layer": LAYER, "round": ROUND, "theme": THEME,
        "site_url": "https://study.chennet.dpdns.org", "validator_version": "r07-structure-v1",
        "counts": index_obj["counts"],
        "branch_status": {
            "A": {"count": len(a_entries), "r01": branch_round_stats["A"]["R01"]["count"],
                  "r02": branch_round_stats["A"]["R02"]["count"], "r03": branch_round_stats["A"]["R03"]["count"], "r04": branch_round_stats["A"]["R04"]["count"],
                  "r05": branch_round_stats["A"]["R05"]["count"], "r06": branch_round_stats["A"]["R06"]["count"], "r07": branch_round_stats["A"]["R07"]["count"], "planned_r03": 6720, "planned_r04": 6720, "planned_r05": 6720, "planned_r06": 6720, "planned_r07": 6720},
            "B": {"count": len(rust_entries), "r01": branch_round_stats["B"]["R01"]["count"],
                  "r02": branch_round_stats["B"]["R02"]["count"], "r03": branch_round_stats["B"]["R03"]["count"], "r04": branch_round_stats["B"]["R04"]["count"],
                  "r05": branch_round_stats["B"]["R05"]["count"], "r06": branch_round_stats["B"]["R06"]["count"], "r07": branch_round_stats["B"]["R07"]["count"], "planned_r03": 820, "planned_r04": 820, "planned_r05": 820, "planned_r06": 820, "planned_r07": 820},
            "C": {"count": len(platform_entries), "r01": branch_round_stats["C"]["R01"]["count"],
                  "r02": branch_round_stats["C"]["R02"]["count"], "r03": branch_round_stats["C"]["R03"]["count"], "r04": branch_round_stats["C"]["R04"]["count"],
                  "r05": branch_round_stats["C"]["R05"]["count"], "r06": branch_round_stats["C"]["R06"]["count"], "r07": branch_round_stats["C"]["R07"]["count"],
                  "planned_r03": 3330, "planned_r04": 3330, "planned_r05": 3330, "planned_r06": 3330, "planned_r07": 3330, "status": platforms_tree["status"]},
            "D": {"count": len(ai_entries), "r01": branch_round_stats["D"]["R01"]["count"],
                  "r02": branch_round_stats["D"]["R02"]["count"], "r03": branch_round_stats["D"]["R03"]["count"], "r04": branch_round_stats["D"]["R04"]["count"],
                  "r05": branch_round_stats["D"]["R05"]["count"], "r06": branch_round_stats["D"]["R06"]["count"], "r07": branch_round_stats["D"]["R07"]["count"],
                  "planned_r03": 820, "planned_r04": 820, "planned_r05": 820, "planned_r06": 820, "planned_r07": 820, "status": ai_tree["status"]},
        },
        "navigation": {
            "sidebars": ["softwareSidebar", "hardwareSidebar", "espSidebar", "othersSidebar",
                         "rustTutorialSidebar", "aiSidebar", "referenceSidebar"],
            "rust_chapters": len([c for c in rust_chapters if c["section_count"] > 0]),
            "rust_topics": len([t for t in rust_topics if t["section_count"] > 0]),
            "ai_modules": len([m for m in ai_modules if m["count"] > 0]),
            "platform_groups": len([g for g in platform_groups if g["count"] > 0]),
        },
        "search": nav_obj["search"], "entry_shards": shard_meta,
        "generation_seconds": gen_seconds,
        "nine_subjects": {"tree_sha256": nine["tree_sha256"], "baseline_match": baseline_ok, "files_modified_after_r01_start": nine_mod},
        "deploy_note": "R07 只生成索引与构建准备，不运行全量 npm run build、不推送、不部署；发布流程见 PROJECT.md 与 docs/结构与工具链说明（第2层·R07）.md",
    }

    sizes = {
        "index.json": write_json(os.path.join(out_dir, "index.json"), index_obj),
        "nav.json": write_json(os.path.join(out_dir, "nav.json"), nav_obj),
        "manifest.json": write_json(os.path.join(out_dir, "manifest.json"), manifest_obj),
    }
    print(json.dumps({
        "ok": True, "generated_at": generated_at, "seconds": gen_seconds,
        "counts": index_obj["counts"],
        "branches": {k: {"count": v["count"], "r01": v["r01"]["count"], "r02": v["r02"]["count"], "r03": v["r03"]["count"], "r04": v["r04"]["count"], "r05": v["r05"]["count"], "r06": v.get("r06", {}).get("count"), "r07": v.get("r07", {}).get("count")} for k, v in index_obj["branches"].items()},
        "duplicates": {"path": len(dup_paths), "doc_id": len(dup_docids), "title": len(dup_titles), "body_sha256": len(dup_shas), "empty_shell": len(empty_shell)},
        "shards": {k: {"count": v["count"], "bytes": v["bytes"]} for k, v in shard_meta.items()},
        "files": sizes,
        "nine_subjects": {"files": nine["file_count"], "baseline_match": baseline_ok, "modified_after_r01_start": nine_mod},
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
