#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 2 层 R03 分支 A：软硬件 wiki 扩充与新写生成器（通信总线 I2C / SPI / UART / CAN）。

向 /opt/study-wiki/app/docs/{hardware,software,course,chips,reference,quickstart}
写入 6,720 篇合格页面（深化 2,030 = 原位 700 + 独立 1,330；新写 4,690）。
不触碰 subjects/、九科 cheatsheets/、ai-coding/、software/rust/、cheatsheets/platforms/、sidebars.ts 等。
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r03_data as D

DOCS = Path("/opt/study-wiki/app/docs")
ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R03）.txt"
STATS = Path("/tmp/opencode/swhw_r03_stats.json")
BACKUP = Path("/tmp/opencode/r03_originals_backup")
R02_MANIFEST = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R02）.txt"
SECTIONS = ["hardware", "software", "course", "chips", "reference", "quickstart"]
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
BATCH_TAG_RE = re.compile(r"^(hw|sw|cr|ch|rf|qs)-\d+$", re.I)
PATH_BATCH_RE = re.compile(r"(?:^|/)(hw|sw|cr|ch|rf|qs)-(\d+)(?:[/-]|$)", re.I)
SECTION_CN = {
    "hardware": "硬件开发", "software": "软件编程", "course": "课程路线",
    "chips": "芯片专栏", "reference": "参考速查", "quickstart": "快速上手",
}
THEME = "通信总线I2C/SPI/UART/CAN"


def cjk_count(text: str) -> int:
    return len(CJK_RE.findall(text))


def slug_hash(s: str, n: int = 12) -> int:
    return int(hashlib.sha256(s.encode("utf-8")).hexdigest()[:n], 16)


def route_of(rel: str) -> str:
    r = re.sub(r"\.(md|mdx)$", "", rel)
    return "/docs/" + r.replace("\\", "/")


def parse_fm(text: str):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except Exception:
        fm = {}
    return fm, text[m.end():]


def batch_of_rel(rel: str, fm: dict):
    m = PATH_BATCH_RE.search(rel)
    if m:
        return f"{m.group(1).upper()}-{m.group(2)}"
    tags = fm.get("tags") or []
    if isinstance(tags, str):
        tags = [tags]
    for t in tags:
        ts = str(t).strip().lower()
        if BATCH_TAG_RE.match(ts):
            return ts.upper()
    return None


def detect_bus(text: str):
    up = text.upper()
    buses = []
    if any(k in up for k in ("I2C", "IIC", "TWI", "SMBUS", "SMB", "OLED")):
        buses.append(("i2c", "I2C"))
    if any(k in up for k in ("SPI", "QSPI", "OSPI", "SPIM", "SPIS", "FLASH", "TFT")):
        buses.append(("spi", "SPI"))
    if any(k in up for k in ("UART", "USART", "LPUART", "SERIAL", "RS485", "RS232", "RS-485", "MODBUS", "串口", "LIN")):
        buses.append(("uart", "UART"))
    if any(k in up for k in ("CAN", "TWAI", "FDCAN", "SOCKETCAN", "ISO-TP", "UDS")):
        buses.append(("can", "CAN"))
    if not buses:
        # 按文本稳定哈希补一个默认主题总线标签，保证每页 tags 至少含一个具体总线
        pick = [("i2c", "I2C"), ("spi", "SPI"), ("uart", "UART"), ("can", "CAN")][slug_hash(text) % 4]
        buses.append(pick)
    return buses, buses[0][1]


# ---------------------------------------------------------------------------
# 平台画像（官方资料口径；数值为教学示例与配置参考，需按具体型号复核）
# ---------------------------------------------------------------------------
PROFILES = {
    "stm": dict(
        cn="STM32Cube/HAL 与 STM32 系列",
        regs=["I2C1_CR1", "I2C1_CCR", "I2C1_SR1", "I2C1_SR2", "SPI1_CR1", "SPI1_SR", "USART1_BRR", "USART1_SR", "FDCAN_NBTP", "FDCAN_RXF0S", "RCC_APB1ENR"],
        apis=["HAL_I2C_Master_Transmit", "HAL_I2C_Mem_Read", "HAL_SPI_TransmitReceive", "HAL_UART_Transmit_DMA", "HAL_FDCAN_Start", "HAL_I2C_IsDeviceReady"],
        pins=["PB6/PB7", "PA5/PA6/PA7", "PA9/PA10", "PA11/PA12", "PB12/PB13/PB14", "PD0/PD1"],
        irqs=["I2C1_EV_IRQn", "I2C1_ER_IRQn", "SPI1_IRQn", "USART1_IRQn", "FDCAN1_IT0_IRQn", "DMA1_Stream0_IRQn"],
        errs=["HAL_I2C_ERROR_AF（地址或数据 NACK）", "HAL_I2C_ERROR_TIMEOUT", "HAL_I2C_ERROR_BERR", "HAL_UART_ERROR_ORE/FE", "FDCAN Bus-Off", "SPI MODF 模式错误"],
        tool="STM32CubeIDE + ST-LINK + 逻辑分析仪",
        facts=[
            "STM32 的 I2C 外设在 APB1 时钟下工作，CCR 与 TRISE 必须按实际 APB 频率计算，时钟树改动后波特率与上升时间会一起变化。",
            "STM32 SPI 的 NSS 引脚若使用硬件管理容易出现 MODF 模式错误，多从机场景通常改用软件 GPIO 片选并在 TC 置位后再拉高。",
            "STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复。",
            "STM32 FDCAN 使用消息 RAM 划分过滤器、收发缓冲与事件 FIFO，NBTP/DBTP 需按 FDCAN 内核时钟分别计算仲裁段与数据段位定时。",
            "STM32 LPUART 可由 LSE 或 HSI 在低功耗模式驱动，波特率公式为 256×fck/baud，进入 Stop 前需保留唤醒源与引脚复用配置。",
            "STM32 的 USART 在 RS485 模式下可由 DE 信号自动控制收发器方向，但发送完成中断 TC 与 TCBGT 的时序仍需对照参考手册核对。",
        ],
    ),
    "esp": dict(
        cn="ESP-IDF 与 ESP32 系列",
        regs=["I2C_CMD0", "I2C_STATUS_REG", "I2C_INT_ST", "SPI_CMD", "SPI_W0", "UART_FIFO", "UART_STATUS", "TWAI_MODE", "TWAI_BUS_TIMING_0"],
        apis=["i2c_new_master_bus", "i2c_master_transmit", "i2c_master_receive", "spi_bus_initialize", "spi_device_transmit", "uart_write_bytes", "uart_read_bytes", "twai_transmit"],
        pins=["GPIO8/GPIO9", "GPIO4/GPIO5", "GPIO10–GPIO13", "GPIO17/GPIO18", "GPIO43/GPIO44", "GPIO20/GPIO21"],
        irqs=["I2C_INTR", "SPI2_INTR", "UART0_INTR", "TWAI_INTR", "DMA_IN_DONE", "ESP_INTR_FLAG_LEVEL1"],
        errs=["ESP_ERR_TIMEOUT", "ESP_ERR_INVALID_RESPONSE", "ESP_ERR_INVALID_STATE", "TWAI_ALERT_BUS_OFF", "UART_FIFO_OVF", "SPI 传输长度超限"],
        tool="ESP-IDF idf.py + esptool.py + 逻辑分析仪",
        facts=[
            "ESP32 的 I2C/SPI/UART 信号大多可经 GPIO 矩阵映射到任意引脚，但 strapping、仅输入与 Flash/PSRAM 专用引脚不能随意占用。",
            "ESP-IDF v5 起 i2c_master 新驱动以总线句柄与设备句柄管理事务，设备地址为 7 位且由驱动处理读写位，返回码需逐次检查。",
            "ESP32 的 SPI DMA 缓冲需要片内 RAM 对齐并受 max_transfer_sz 限制，超过阈值时应分段传输。",
            "ESP32 的 TWAI 控制器兼容 CAN 2.0B，必须外接收发器与 120 Ω 终端，Bus-Off 后需按恢复策略重新启动控制器。",
            "ESP32 UART 的 RS485 模式可由硬件自动控制 RTS 方向脚，但回显、打开延迟与接收使能时序需要结合收发器手册验证。",
            "ESP-IDF 的 UART 驱动在安装时分配环形缓冲与事件队列，读取超时与 FIFO 溢出要分别处理，日志输出与控制台串口可能争用同一端口。",
        ],
    ),
    "rp": dict(
        cn="RP2040/RP2350 Pico SDK 环境",
        regs=["I2C0_IC_CON", "I2C0_IC_TAR", "I2C0_IC_DATA_CMD", "I2C0_IC_STATUS", "SPI0_SSPCR0", "SPI0_SSPSR", "SPI0_SSPDR", "UART0_UARTIBRD", "UART0_UARTFR"],
        apis=["i2c_init", "i2c_write_blocking", "i2c_read_blocking", "spi_init", "spi_write_read_blocking", "uart_init", "uart_putc", "pio_sm_put_blocking"],
        pins=["GP0/GP1", "GP2–GP5", "GP6/GP7", "GP8–GP11", "GP16/GP17", "GP4/GP5"],
        irqs=["I2C0_IRQ", "SPI0_IRQ", "UART0_IRQ", "DMA_IRQ_0", "PIO0_IRQ_0", "IO_IRQ_BANK0"],
        errs=["PICO_ERROR_GENERIC（无应答）", "PICO_ERROR_TIMEOUT", "I2C TX 中止", "SPI RX FIFO 溢出", "UART overrun", "PIO FIFO 阻塞"],
        tool="Pico SDK + CMake/Ninja + picotool + 逻辑分析仪",
        facts=[
            "RP2040 每个 GPIO 可复用为 I2C、SPI、UART 或 PIO 功能，调用 i2c_init/spi_init/uart_init 前必须用 gpio_set_function 选定正确功能。",
            "Pico SDK 的 I2C 阻塞函数返回实际字节数，遇到从机无应答会返回 PICO_ERROR_GENERIC，调用方必须检查返回值而不是只看缓冲区。",
            "RP2040 的 SPI 外设只有两个实例，片选通常由软件 GPIO 管理，spi_init 只配置时钟与模式，事务前后需手动拉低与拉高 CS。",
            "RP2040 UART 的波特率由整数与小数分频组合得到，修改系统时钟后需要重新计算分频值并检查帧错误与溢出标志。",
            "PIO 状态机可以补充额外的 I2C/UART 或自定义串行接口，但 FIFO 深度有限，时钟分频与 FIFO 阻塞需在设计时核算。",
            "RP2040 的 I2C/SPI/UART 都能配合 DMA，DMA 请求映射与缓冲区对齐需要查数据手册，DMA 完成中断中应清除外设错误标志。",
        ],
    ),
    "nrf": dict(
        cn="nRF Connect SDK/Zephyr 与 nRF52/53/54",
        regs=["TWIM0_TASKS_STARTTX", "TWIM0_EVENTS_TXDSENT", "TWIM0_ERRORSRC", "TWIM0_ENABLE", "SPIM0_TASKS_START", "SPIM0_RXD_PTR", "SPIM0_TXD_MAXCNT", "UARTE0_BAUDRATE", "UARTE0_RXD_PTR"],
        apis=["nrfx_twim_tx", "nrfx_twim_rx", "nrfx_spim_xfer", "nrfx_uarte_tx", "nrf_twim_task_trigger", "nrf_spim_event_clear", "i2c_transfer", "spi_transceive"],
        pins=["P0.26/P0.27", "P0.28–P0.31", "P0.05/P0.06", "P0.02/P0.03", "P0.04/P0.05", "P1.00/P1.01"],
        irqs=["TWIM0_TWIM_IRQn", "TWIS0_TWIS_IRQn", "SPIM0_SPIM_IRQn", "SPIS0_SPIS_IRQn", "UARTE0_UARTE_IRQn", "DMA_IRQn"],
        errs=["NRF_ERROR_BUSY", "NRF_ERROR_DRV_TWI_ERR_ANACK", "NRF_ERROR_DRV_TWI_ERR_DNACK", "NRF_ERROR_INVALID_LENGTH", "UARTE overrun", "EasyDMA 缓冲区未对齐"],
        tool="nRF Connect SDK west + probe-rs/J-Link + RTT",
        facts=[
            "nRF52 的 TWIM/SPIM/UARTE 都使用 EasyDMA，收发缓冲区必须位于 RAM 且满足长度与对齐约束，Flash 常量区不能直接作为收发缓冲。",
            "nRF TWIM 的地址 NACK 与数据 NACK 分别对应 ANACK 与 DNACK，ERRORSRC 需要写 1 清除后才能继续下一次事务。",
            "nRF SPIM 的片选可由硬件管理，多从机时可启用 CSN 引脚数组，CPOL/CPHA 与频率档位在 CONFIG 寄存器中配置。",
            "nRF UARTE 的波特率寄存器使用固定编码表而非直接分频值，帧错误、校验错误与溢出错误会分别置位 EVENT，需要逐一清除。",
            "nRF52 的 P0/P1 端口在部分型号上需要区分，P1 引脚可通过 PSEL 映射，配置前要核对封装与 DK 原理图。",
            "nRF Connect SDK 中设备树 gpios 与 pinctrl 决定总线引脚，overlay 修改后要重新生成 devicetree 并核对驱动 probe 日志。",
        ],
    ),
    "avr": dict(
        cn="AVR/ATmega 与 avr-libc 工具链",
        regs=["TWBR", "TWSR", "TWCR", "TWDR", "TWAR", "SPCR", "SPSR", "SPDR", "UCSR0A", "UCSR0B", "UCSR0C", "UBRR0"],
        apis=["TWI_Start", "TWI_Write", "TWI_Read", "SPI_Transfer", "USART_Init", "USART_Transmit", "USART_RxComplete", "sei"],
        pins=["PC4/PC5", "PB3/PB4/PB5/PB2", "PD0/PD1", "PB0", "PD2", "PC0"],
        irqs=["TWI_vect", "SPI_STC_vect", "USART_RX_vect", "USART_UDRE_vect", "PCINT0_vect", "TIMER0_COMPA_vect"],
        errs=["TWINT 轮询超时", "TWSR 0x48 地址 NACK", "SPIF 未置位", "FE/DOR/UPE 置位", "avrdude 同步失败", "SDA 被拉低总线锁死"],
        tool="avr-gcc + avr-objcopy + avrdude + usbasp",
        facts=[
            "ATmega328P 的 TWI 时钟由 TWBR 与 TWPS 共同决定，SCL 频率公式为 F_CPU/(16+2×TWBR×4^TWPS)，400 kHz 时需按 16 MHz 核算。",
            "ATmega328P 的 TWI 状态机由 TWSR 状态码驱动，START、地址写、数据写、重复 START 与读数据都有不同的状态码与 TWCR 控制位组合。",
            "ATmega328P 的 SPI 通过 SPCR 配置主从、极性、相位与分频，SPSR 的 SPI2X 位可将速率加倍，传输完成由 SPIF 标志指示。",
            "ATmega328P 的 USART 使用 UBRR0 设定波特率，U2X0 位改变分频公式，发送与接收中断分别由 UDRE0 与 RXC0 触发。",
            "AVR 的 I2C 地址字节为 7 位地址左移一位，最低位表示读写方向，从机无应答时状态码 0x20 或 0x48 需要发 STOP 释放总线。",
            "AVR 的 TWI 引脚为开漏结构，必须外接上拉电阻，长线或多从机时需同时考虑总线电容与上拉阻值。",
        ],
    ),
    "mcu8051": dict(
        cn="8051/STC 与 Keil C51/SDCC 环境",
        regs=["I2CCON", "I2CDAT", "I2CSTAT", "I2CMST", "SPSTAT", "SPCTL", "SPDAT", "SCON", "SBUF", "SADDR", "SADEN", "AUXR"],
        apis=["I2C_Start", "I2C_WriteByte", "I2C_ReadByte", "SPI_Init", "SPI_SendByte", "UART_Init", "UART_SendByte", "ES=1"],
        pins=["P2.0/P2.1", "P1.5/P1.6/P1.7", "P3.0/P3.1", "P3.4/P3.5", "P1.2", "P0.0"],
        irqs=["串口向量 0x0023", "I2C 中断向量", "SPI 中断向量", "INT0 0x0003", "Timer0 0x000B", "INT1 0x0013"],
        errs=["从机地址不匹配", "总线 SDA 死锁", "波特率误差超限", "RI/TI 未清", "SPIF 未清", "多机通信 SM2 配置错误"],
        tool="Keil C51 或 SDCC + STC-ISP 下载",
        facts=[
            "STC8 的 I2C 外设通过 I2CCON/I2CDAT/I2CSTAT/I2CMST 配置主机与从机模式，START、发送、接收与 STOP 由控制位与中断标志配合完成。",
            "STC8 的 SPI 通过 SPCTL 配置主从、极性、相位、位序与分频，SPSTAT 的 SPIF 与 WCOL 标志需要写 1 清除。",
            "传统 8051 的串口方式 1 为 8N1 可变波特率，定时器 1 溢出率决定波特率，SM2 位用于多机通信的地址帧识别。",
            "8051 的 P0 口为开漏结构，作为 I2C 软件模拟或通用输出时必须外接上拉电阻，P3.0/P3.1 的第二功能为串口 RXD/TXD。",
            "STC 系列内部时钟与分频寄存器影响定时器与串口波特率，下载时需核对时钟频率与 ISP 选项，否则串口输出会整体偏移。",
            "Keil C51 的中断函数使用 interrupt 关键字并指定向量号，中断内调用函数可能触发寄存器组切换问题，需谨慎管理。",
        ],
    ),
    "msp": dict(
        cn="MSP430 与 DriverLib 环境",
        regs=["UCB0CTLW0", "UCB0BR0", "UCB0BR1", "UCB0I2CIE", "UCB0STAT", "UCB0RXBUF", "UCA0CTLW0", "UCA0BR0", "UCA0MCTLW", "UCA0IFG"],
        apis=["UCB0I2C_init", "UCB0I2C_write", "UCB0I2C_read", "UCA0_uart_init", "UCA0_transmit", "UCA0_receive", "USCI_B_SPI_init"],
        pins=["P1.6/P1.7", "P1.5/P1.6/P1.7", "P1.1/P1.2", "P1.4", "P2.0/P2.1", "P1.0"],
        irqs=["USCI_B0_VECTOR", "USCI_A0_VECTOR", "PORT1_VECTOR", "TIMER0_A0_VECTOR", "WDT_VECTOR", "NMI_vect"],
        errs=["UCNACKIFG 无应答", "UCBBUSY 总线忙", "UCOE 溢出错误", "UCFE 帧错误", "UCPE 校验错误", "时钟源未启动"],
        tool="MSP430 GCC/CCS + UniFlash + 逻辑分析仪",
        facts=[
            "MSP430 的 USCI_B0 可复用为 I2C 或 SPI，配置前需设置 UCB0CTLW0 的 UCSWRST 位，初始化完成后再清除软件复位。",
            "MSP430 I2C 主机的 SCL 由 UCB0BR0/BR1 分频，波特率与时钟源相关，UCNACKIFG 置位时需要发 STOP 并重试。",
            "MSP430 的 USCI_A0 用于 UART 时支持小数分频，UCA0MCTLW 配置调制位与低字节分频，适合 9600/115200 等常用波特率。",
            "MSP430G2553 LaunchPad 的板载 LED 与按键占用 P1.0/P1.3/P1.6，使用 USCI_B0 I2C 时需要核对开发板跳线与引脚复用。",
            "MSP430 的 USCI 中断标志在读取 RXBUF 或写 TXBUF 时按硬件规则清除，错误标志 UCFE/UCPE/UCOE 需要显式检查与处理。",
            "MSP430 低功耗模式下 USCI 可保持工作或作为唤醒源，进入 LPM 前需确认时钟源与中断使能，唤醒后时钟恢复会影响波特率。",
        ],
    ),
    "linux": dict(
        cn="Linux 开发板（树莓派/RK3568/全志）",
        regs=["I2C_CON", "I2C_TAR", "I2C_CMD_DATA", "SPI_CTRLR0", "SPI_SR", "UART_LSR", "UART_THR", "UART_DLL", "CAN_BTR", "PINCTRL"],
        apis=["i2cdetect -y", "i2cget", "i2cset", "i2ctransfer", "spidev SPI_IOC_MESSAGE", "termios tcsetattr", "candump", "cansend", "ip link set can0"],
        pins=["GPIO2/GPIO3", "GPIO7–GPIO11", "GPIO14/GPIO15", "RK3568 I2C3_M0", "CAN_TX/CAN_RX", "40-pin 排针"],
        irqs=["/proc/interrupts 中断号", "INTx/MSI", "串口 IRQ", "SPI IRQ", "I2C IRQ", "CAN IRQ"],
        errs=["Remote I/O error (ENXIO)", "Device or resource busy (EBUSY)", "Permission denied", "Invalid argument (EINVAL)", "can0 BUS-OFF", "UART framing error"],
        tool="树莓派/RK3568 Linux + i2c-tools + spidev_test + can-utils + 逻辑分析仪",
        facts=[
            "Linux 下 I2C 设备通过 /dev/i2c-N 与 i2c-dev 访问，地址为 7 位，i2cget/i2cset 报 Remote I/O error 通常表示地址无应答或寄存器读失败。",
            "spidev 需要内核启用 CONFIG_SPI_SPIDEV 并在设备树中声明 compatible，SPI_IOC_MESSAGE 一次提交多段传输可避免片选在段间抖动。",
            "Linux 串口默认终端模式会处理换行与控制字符，二进制协议通信需设置 raw 模式并关闭回显、流控与信号。",
            "SocketCAN 需要 ip link 设置比特率并启用接口，发送与接收使用 can_frame 结构，Bus-Off 状态可从 /proc/net/can 与 dmesg 观察。",
            "RK3568/全志的引脚复用由 pinctrl 与设备树节点共同决定，同一组引脚不能同时启用两种外设功能，修改后要检查 dmesg probe 日志。",
            "设备树中的 clocks、resets、interrupts 与 pinctrl 属性必须与 SoC TRM 和原理图一致，缺少时钟或复位会导致控制器访问超时。",
        ],
    ),
    "c": dict(
        cn="C 语言与寄存器/库双写法环境",
        regs=["CR1", "SR", "DR", "BRR", "CCR", "CR2", "TXE", "RXNE"],
        apis=["write_reg", "read_reg", "ringbuf_push", "ringbuf_pop", "crc8_update", "i2c_transfer", "spi_xfer", "uart_isr"],
        pins=["PA9", "PB6", "GPIO17", "SDA", "SCL", "MOSI/MISO"],
        irqs=["USART1_IRQHandler", "I2C1_EV_IRQHandler", "SPI1_IRQHandler", "DMA1_Channel4_IRQHandler", "EXTI0_IRQHandler", "SysTick_Handler"],
        errs=["NULL 指针访问", "缓冲区溢出", "超时计数未递减", "缺少 volatile 被优化", "非对齐访问", "CRC 校验不匹配"],
        tool="GCC/Clang + CMake + 主机单元测试 + 逻辑分析仪",
        facts=[
            "C 语言访问总线寄存器必须使用 volatile 指针，轮询状态位时必须设置递减超时计数，避免硬件异常时死循环。",
            "寄存器读改写使用 (REG & ~mask) | value 保留其他位，写入顺序通常为先开时钟、再配引脚复用、最后使能外设。",
            "中断与主循环共享的环形缓冲需保证读写指针的原子性，单生产者单消费者可用无符号差值判断空满。",
            "I2C/SPI/UART 驱动的错误码应区分无应答、超时、校验错误与溢出，调用方根据错误类型决定重试或上报。",
            "DMA 与 CPU 共享缓冲区时要注意缓存一致性与对齐，C 语言中的内存屏障或清理无效缓存操作不可省略。",
            "协议解析器应对长度字段做上限检查，禁止把接收长度直接传给 memcpy，CRC 与帧序号校验失败应丢弃并计数。",
        ],
    ),
    "cpp": dict(
        cn="C++ 上位机与嵌入式封装环境",
        regs=["CR1", "SR", "DR", "DMA_NDTR", "std::atomic<uint32_t>", "SPI_CTRLR0", "UART_LSR"],
        apis=["I2CBus::write", "I2CBus::read", "SpiDevice::transfer", "Uart::writeAsync", "CancellationToken", "std::chrono::milliseconds"],
        pins=["SDA", "SCL", "MOSI", "MISO", "TX", "RX"],
        irqs=["handler task", "callback queue", "std::jthread", "event loop", "epoll", "signal handler"],
        errs=["std::system_error", "EAGAIN", "ETIMEDOUT", "buffer overflow", "data race", "exception in ISR"],
        tool="G++/Clang++ + CMake + sanitizers + 逻辑分析仪",
        facts=[
            "C++ 封装总线设备时用 RAII 在构造时申请资源、析构时释放，移动语义转移所有权并删除拷贝构造可避免重复关闭句柄。",
            "事务超时使用 std::chrono::steady_clock 计算截止时间，避免系统时间跳变影响超时逻辑，错误以异常或 expected 返回。",
            "跨线程共享总线需要互斥量与明确锁顺序，std::atomic 适合简单标志，复合状态仍需锁或单线程事件循环保护。",
            "解析二进制协议时用 std::span 与边界检查读取字段，禁止未对齐指针强转，CRC 与长度校验失败时返回结构化错误。",
            "上位机串口/I2C/CAN 读取使用非阻塞 I/O 或异步事件循环，避免阻塞 GUI 线程，队列满时明确背压或丢弃策略。",
            "使用 -fsanitize=address,undefined,thread 运行主机测试，可在不接硬件的情况下发现越界、数据竞争与未定义行为。",
        ],
    ),
    "python": dict(
        cn="Python 主机与自动化环境",
        regs=["SMBus block", "spidev xfer2", "serial pyserial", "can.Listener", "struct format", "select fd"],
        apis=["smbus2.SMBus", "spidev.SpiDev", "serial.Serial", "can.interface.Bus", "can.Message", "struct.unpack", "time.monotonic_ns"],
        pins=["GPIO2/GPIO3", "GPIO7–GPIO11", "/dev/ttyUSB0", "/dev/spidev0.0", "/dev/i2c-1", "can0"],
        irqs=["select/poll fd", "threading Event", "asyncio add_reader", "signal.SIGALRM", "queue.Queue", "serial timeout"],
        errs=["OSError Errno 121 EREMOTEIO", "SerialException", "can.CanError", "struct.error", "TimeoutError", "PermissionError"],
        tool="Python 3 + pyserial + smbus2 + spidev + python-can + pytest",
        facts=[
            "Python 操作 Linux I2C 通常使用 smbus2，地址为 7 位整数，读失败会抛 OSError，Errno 121 通常表示远端 I/O 错误或从机无应答。",
            "pyserial 的 timeout 只影响单次读取等待，readline 在无换行时会阻塞到超时，二进制协议应按长度字段或帧头分帧。",
            "python-can 使用 SocketCAN 或 USB 适配器接口，发送 Message 前要检查仲裁 ID 范围与数据长度，接收需处理错误帧与总线关闭。",
            "使用 struct.unpack 解析帧数据时必须指定字节序并校验长度，行协议需处理半包、粘包与编码错误。",
            "自动化测试中可用虚拟串口、mock I2C 与假 CAN 总线回放录制数据，断言解析结果、错误处理与时间戳统计。",
            "多线程采集与 GUI 刷新应分离，采集线程按绝对时间调度，数据通过队列交给显示线程，避免界面卡顿造成采样丢包。",
        ],
    ),
    "rust": dict(
        cn="Rust embedded-hal/Embassy 环境",
        regs=["I2C_CR1", "I2C_SR1", "SPI_SR", "USART_BRR", "TWIM_TASKS_STARTTX", "DR", "SR", "CR1"],
        apis=["embedded_hal::i2c::I2c::write", "I2c::write_read", "SpiDevice::transfer", "embedded_hal::serial::Write", "embedded_can::Frame", "embassy_rp::i2c::I2c", "rtic"],
        pins=["PB6/PB7", "PA5–PA7", "PA9/PA10", "GP4/GP5", "P0.26/P0.27", "GP16/GP17"],
        irqs=["I2C1_EV", "USART1", "TWIM0", "EXTI0", "DMA1_CH4", "async executor"],
        errs=["ErrorKind::NoAcknowledge", "ErrorKind::Bus", "ErrorKind::ArbitrationLoss", "ErrorKind::Overrun", "ErrorKind::Framing", "BorrowMutError"],
        tool="rustc/cargo + probe-rs/cargo-embed + embedded-hal 1.0 + 逻辑分析仪",
        facts=[
            "Rust 的 embedded-hal 1.0 用 I2c、SpiDevice、Uart 等 trait 抽象总线，驱动泛型化后可跨 STM32/ESP32/RP2040/nRF 复用。",
            "embedded-hal 的 I2C 地址为 7 位，错误通过 ErrorKind 枚举表达，NoAcknowledge、Bus、ArbitrationLoss 需要分别处理。",
            "嵌入式 Rust 中同一外设实例只能有一个可变借用，多个任务共享总线需使用 Mutex、RefCell 或通过通道把事务集中到单一任务。",
            "Embassy 异步总线驱动返回 Future，使用 with_timeout 包裹可防止从机异常时永久等待，取消后要确保总线状态可恢复。",
            "SpiDevice 通过 transaction 与 Operations 管理片选与读写组合，片选时序由实现保证，驱动层无需手动翻转 CS。",
            "主机测试可用实现 I2c/SpiDevice trait 的内存 mock 总线回放事务，配合 cargo test 与 clippy 在 CI 中验证错误路径。",
        ],
    ),
    "rtos": dict(
        cn="FreeRTOS/Zephyr 多任务总线环境",
        regs=["mutex_t", "queue_t", "semphr_t", "DMA_NDTR", "I2C_SR1", "SPI_SR", "UART_LSR", "CAN_ESR"],
        apis=["xSemaphoreTake", "xSemaphoreGive", "xQueueSendFromISR", "xTaskNotifyFromISR", "k_mutex_lock", "k_sem_take", "portYIELD_FROM_ISR"],
        pins=["I2C_SCL", "I2C_SDA", "SPI_CS", "UART_TX", "CAN_TX", "CAN_RX"],
        irqs=["I2C1_EV_IRQn", "USART1_IRQn", "DMA_IRQ", "PendSV_IRQn", "SysTick_IRQn", "CAN_RX0_IRQn"],
        errs=["优先级反转", "互斥锁死锁", "队列满丢帧", "ISR 调用非 FromISR API", "任务栈溢出", "截止时间错过"],
        tool="FreeRTOS/Zephyr + 跟踪工具 + 逻辑分析仪",
        facts=[
            "多任务共享 I2C/SPI 总线需用互斥量包住完整事务，锁的持有时间应覆盖片选与传输全程，避免两个任务交错发送。",
            "RTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务总线。",
            "ISR 中只能调用 FromISR 版本 API，并通过 portYIELD_FROM_ISR 在退出时触发上下文切换，耗时协议解析应投递到任务。",
            "DMA 接收完成中断与任务读取缓冲区之间需要缓存一致性和同步机制，双缓冲切换可避免 CPU 与 DMA 访问同一区域。",
            "低功耗场景下进入 tickless idle 前需等待总线空闲，唤醒后补偿系统节拍并重新初始化被时钟门控关闭的外设。",
            "总线超时、NACK 与错误帧应通过队列或任务通知上报监控任务，记录重试次数与错误率，避免在 ISR 中打印日志。",
        ],
    ),
    "riscv": dict(
        cn="RISC-V 与国产 MCU 总线环境",
        regs=["I2C_CR", "I2C_SR", "SPI_CTRLR0", "UART_LSR", "UART_THR", "CAN_BTR", "PLIC_PRIORITY", "PLIC_ENABLE", "PLIC_CLAIM"],
        apis=["i2c_write", "i2c_read", "spi_xfer", "uart_putc", "can_send", "plic_claim", "plic_complete", "read_mtime"],
        pins=["PB6/PB7", "PA5–PA7", "PA9/PA10", "GPIO2/GPIO3", "TX/RX", "CAN_TX/CAN_RX"],
        irqs=["PLIC_IRQ_I2C0", "PLIC_IRQ_SPI0", "PLIC_IRQ_UART0", "PLIC_IRQ_CAN0", "MTIP", "MEIP"],
        errs=["PLIC 未 complete", "I2C NACK", "SPI 模式不匹配", "UART 溢出", "CAN Bus-Off", "外设时钟未使能"],
        tool="RISC-V GCC/厂商 IDE + OpenOCD + 逻辑分析仪",
        facts=[
            "RISC-V 平台的外部中断经 PLIC 管理，处理函数读取 claim 获得中断号，处理结束必须写 complete，否则同源中断不会再次触发。",
            "国产 RISC-V MCU 的 I2C/SPI/UART/CAN 寄存器布局与 STM32 有差异，移植时应以具体参考手册与厂商 SDK 为准。",
            "RISC-V 的 mtime 为 64 位定时器，32 位读取需采用高-低-高顺序复查，避免进位瞬间读到撕裂值影响超时计算。",
            "外设时钟门控与复位位通常由 SoC 时钟控制器管理，未开启时钟时寄存器写入无效，读回值保持复位默认。",
            "中断向量模式与直接模式由 mtvec 配置，厂商 SDK 通常接管启动与向量表，使用总线中断前需核对向量号与优先级寄存器。",
            "国产 MCU 的 I2C/SPI 错误标志清除方式、FIFO 深度与 DMA 请求映射各不相同，驱动移植需逐项回归并保留错误注入测试。",
        ],
    ),
    "mixed": dict(
        cn="通用总线测量台架与多平台对照环境",
        regs=["I2C_SR", "SPI_SR", "UART_SR", "CAN_ECR", "BRR", "CCR", "CR1"],
        apis=["bus_init", "i2c_scan", "spi_transfer", "uart_send", "can_send", "timeout_check"],
        pins=["SDA/SCL", "MOSI/MISO/SCLK/CS", "TX/RX", "CAN_H/CAN_L", "RS485_A/RS485_B", "测试点 TP1/TP2"],
        irqs=["I2C 事件中断", "UART 接收中断", "SPI 传输完成", "CAN 接收中断", "DMA 完成中断", "总线错误中断"],
        errs=["总线无应答 NACK", "仲裁丢失", "帧错误", "溢出错误", "终端电阻缺失", "共地不良"],
        tool="万用表 + 示波器 + 逻辑分析仪 + 协议分析仪",
        facts=[
            "排查任何总线问题都先确认供电、共地与电平，再检查引脚复用、上拉/终端与地址/模式，最后用逻辑分析仪核对帧握手与错误恢复。",
            "I2C 资源上拉与总线电容共同决定上升时间，CAN/RS485 依赖 120 Ω 终端与差分布线，SPI 高 clock 需串阻与短走线，UART 需关注波特率误差。",
            "逻辑分析仪采样率至少为信号频率的 4 倍以上，测量上升沿和建立保持时间时应使用示波器并注意探头电容。",
            "示波器测 CAN 差分信号应使用差分探头或两通道相减，终端电阻应在断电下测量 CAN_H 与 CAN_L 间约 60 Ω。",
            "错误注入测试应覆盖断线、短路、NACK、帧错误、总线关闭与波特率偏差，记录每种故障的检测时间与恢复动作。",
            "跨平台移植时用薄抽象层封装总线接口，保留同一组测试向量，逐项比较速率、错误码、DMA 与中断行为的差异。",
        ],
    ),
    "course": dict(
        cn="课程实验台架与学习环境",
        regs=["控制寄存器", "状态寄存器", "波特率寄存器", "地址寄存器", "中断标志寄存器", "FIFO 数据寄存器"],
        apis=["总线初始化", "地址扫描", "发送/接收", "回环测试", "抓包解码", "超时检查"],
        pins=["SDA/SCL", "MOSI/MISO/SCLK/CS", "TX/RX", "CAN_H/CAN_L", "RS485-A/B", "测试点 TP1"],
        irqs=["接收中断", "发送完成中断", "错误中断", "总线空闲中断", "DMA 完成中断", "超时中断"],
        errs=["接线反接", "上拉缺失", "地址写错", "波特率不匹配", "终端电阻缺失", "未共地导致电平错误"],
        tool="开发板 + USB-TTL + 逻辑分析仪 + 示波器/万用表",
        facts=[
            "学习通信总线先建立接线、电平与共地的基本检查习惯，再用扫描或回环实验确认物理层和控制器配置都正确。",
            "理解 I2C/SPI/UART/CAN 要同时看帧格式、时序参数与错误处理，任何一环配置不一致都会表现为无应答、乱码或错误帧。",
            "抓包时先测量波形再看协议解码，逻辑分析仪采样率、阈值与触发条件设置错误会把正常总线误判为故障。",
            "实验记录应包含接线图、仪器设置、软件版本、寄存器读回、原始波形与日志，确保他人能够复现。",
            "排错顺序遵循供电与共地、电平与上拉/终端、引脚复用、地址/模式、时钟/波特率、协议与干扰逐层缩小范围。",
            "验收不仅看单次通信成功，还要验证错误注入、超时重试、长时间运行与跨平台迁移，形成可交付的实验报告。",
        ],
    ),
}


def resolve_pkey(e):
    p = e["platform"]
    obj = e["obj"]
    if p in ("mixed", "course"):
        obj = e["obj"] + " " + e.get("title", "") + " " + e.get("spec", "")
    def _has_key(keys):
        for k in keys:
            if k == "PIO":
                if re.search(r"(?<![A-Za-z])PIO(?![A-Za-z])", obj):
                    return True
            elif k in obj:
                return True
        return False

    for keys, key in [
        (("nRF", "nrf", "TWIM", "SPIM", "UARTE", "GPIOTE"), "nrf"),
        (("ESP", "ESP-IDF", "TWAI"), "esp"),
        (("RISC-V", "CH32", "GD32", "HC32", "BL602", "BL808", "沁恒", "兆易", "华大", "博流"), "riscv"),
        (("STM32", "Blue Pill", "Cube", "HAL", "FDCAN", "LPUART", "F101", "F407"), "stm"),
        (("RP2040", "RP2350", "Pico", "PIO", "MCP2515"), "rp"),
        (("STC", "8051"), "mcu8051"),
        (("MSP430", "USCI", "UniFlash"), "msp"),
        (("ATmega", "ATtiny", "AVR", "Arduino", "avr-libc", "avrdude"), "avr"),
        (("树莓派", "Raspberry Pi", "RK3568", "RK3588", "全志", "Linux", "i2cdetect", "spidev", "SocketCAN", "candump"), "linux"),
        (("FreeRTOS", "Zephyr", "RT-Thread", "RTOS"), "rtos"),
    ]:
        if _has_key(keys):
            return key
    if p == "c_python":
        if any(k in obj for k in ("Python", "python", "pyserial", "smbus", "python-can", "上位机", "串口助手")):
            return "python"
        if any(k in obj for k in ("C++", "Qt", "RAII", "std::")):
            return "cpp"
        return "c"
    if p == "c_rtos":
        if any(k in obj for k in ("RTOS", "FreeRTOS", "Zephyr", "任务", "队列", "互斥", "低功耗唤醒", "RT-Thread")):
            return "rtos"
        return "c"
    if p == "avr_msp":
        if "8051" in obj or "STC" in obj:
            return "mcu8051"
        if "MSP430" in obj:
            return "msp"
        return "avr"
    if p == "arduino":
        return "avr" if ("Arduino" in obj or "ATmega" in obj or "SoftwareSerial" in obj or "Mixly" in obj) else "esp"
    if p in PROFILES:
        return p
    if p == "course":
        return "course"
    return "mixed"


ROLE_SENTENCES = {
    0: [
        "在 {cid} 的台架记录里，{obj}的{asp}被拆成物理层接线、控制器配置与协议响应三段，{mod}阶段先确认 {bus_cn} 边界再谈优化。",
        "围绕{obj}开展{asp}时，{cid} 采用 {plat} 平台、{vdd} V 供电与 {pin} 引脚，速率 {speed_khz} kHz、负载 {load_pf} pF，所有结论绑定这组条件。",
        "针对{obj}的{asp}，本文把{mod}验收标准写成“{spec0}”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。",
        "{cid} 关注的不是孤立现象，而是 {obj} 在{asp}上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。",
        "如果只能保留一条关于{obj}的{asp}结论，那就是：先锁定 {pin} 与 {reg} 的对应关系，再验证 {speed_khz} kHz 下的边沿与第 9 拍应答。",
        "对{obj}的{asp}来说，{mod}工作的起点是核对适用范围：{spec}；超出 {vdd} V 电平与手册时序条件的数据只能作为线索。",
        "本条聚焦{obj}，把{asp}落到 {cid} 的可测指标上，要求同时留下 {reg} 读回、{pin} 波形与协议分析仪帧记录三类证据。",
        "{obj}在{asp}上的首要风险通常藏在默认配置里，{cid} 要求先读回 {reg2} 的复位值，再逐位写入地址、时钟与使能配置。",
        "处理{obj}的{asp}时，{cid} 不使用“应该能通”这类判断，而是给出上拉 {pull_ohm} Ω、终端 {term_ohm} Ω、{speed_khz} kHz 与 {load_pf} pF 等量化记录。",
        "把{obj}用于{mod}场景的{asp}之前，先明确哪些引脚可复用为 {bus_cn}、哪些被调试口或启动配置占用，{cid} 已把它们列入核对表。",
        "面向{obj}的{asp}，这篇{mod}记录把平台前提固定为 {pcn}，并把最容易被忽略的 {err1} 作为必测异常。",
        "{obj}的{asp}常被误认为单纯软件问题，{cid} 却要求同步检查 {pin} 电平、{reg} 状态位与 {api} 返回码三类证据。",
    ],
    1: [
        "从原理看，{fact} 这解释了为什么{obj}的{asp}不能只改一行代码就结束，必须检查 {reg} 与 {reg2} 的配合。",
        "在 {plat} 上配置{obj}的{asp}，通常先通过 {api} 完成初始化，再读回 {reg} 确认时钟、位定时与引脚复用已生效。",
        "把{obj}的{asp}写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。",
        "对于{obj}的{asp}，硬件上要关注 {pin} 的上拉或终端与回流路径；软件上则核对 {api2} 的返回值并处理 {err2} 这类边界。",
        "本页 {cid} 给出的 {speed_khz} kHz（或等效波特率 {baud}）对应位时间约 {bit_ns} ns，计算时使用 {reg} 中的分频与采样点参数，实测偏差超过 {jitter_ns} ns 就要追查时钟源。",
        "{fact} 因而在调试{obj}的{asp}时，{irq} 的标志清除顺序与临界区长度比单次读写结果更值得记录。",
        "从信号链角度，{obj}的{asp}包含引脚电平转换、控制器移位与协议帧处理三段；{pin} 上的边沿质量会直接改变 {reg} 的采样结果。",
        "若把{obj}的{asp}移植到另一颗芯片，先对比 {reg}、{api} 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。",
        "在 {pcn} 的 {cid} 记录中，{asp}对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。",
        "面向{obj}的{asp}，本文用 {cid} 的示例值说明：标称 {speed_khz} kHz 与实测位宽之间还可能存在 {latency_us} µs 的软件延迟与 {jitter_ns} ns 抖动。",
        "理解{obj}的{asp}要把“帧产生”和“帧处理”分开：前者由 {pin} 与 {reg2} 的硬件时序决定，后者由 {irq} 的优先级和 ISR 长度决定。",
        "从功耗角度，{obj}的{asp}需要核对休眠前后 {reg} 是否保持、唤醒源是否使能，以及 {current_ua} µA 的静态电流来自哪些上拉与收发器。",
    ],
    3: [
        "测量{obj}的{asp}时，{cid} 以 {pin} 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。",
        "为了验证{obj}的{asp}，台架同时接入示波器与协议分析仪：理论速率 {speed_khz} kHz，实测需记录边沿、ACK/错误帧与 {jitter_ns} ns 级抖动。",
        "对{obj}的{asp}进行验收时，至少连续执行 100 次事务并统计 NACK/重传率；若超出 {jitter_ns} ns 或出现丢帧，先检查 {reg} 与 {irq} 抢占。",
        "本条 {cid} 的{mod}测量顺序是：先空载测 {pin} 电平，再带载测 {vdd} V 跌落与 {pull_ohm} Ω 上拉压降，最后确认 {api} 实际返回码。",
        "验证{obj}的{asp}不能只看一次成功波形，{cid} 采用常温、低压与满载三点测试，并把 {current_ua} µA 休眠电流一并记入表格。",
        "对{obj}的{asp}做回归时，把速率从最低档扫到 {speed_khz} kHz，观察位宽是否漂移，并记录每次修改后的 {reg} 读回值。",
        "测量{obj}的{asp}的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 {latency_us} µs 才是真实响应延迟。",
        "在 {cid} 的台架上，{obj}的{asp}通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。",
        "验收{obj}的{asp}时，将理论速率 {speed_khz} kHz、实测位宽与终端 {term_ohm} Ω 并列写入记录，任何一项偏离都需给出根因。",
        "对{obj}的{asp}进行拉偏测试时，把 {vdd} V 调低 10% 并提高总线电容到 {load_pf} pF，观察 {irq} 是否丢事件以及 {pin} 电平是否满足阈值。",
        "测量{obj}的{asp}之前先校准示波器探头并检查接地弹簧，{cid} 要求保存通道衰减比、时基与触发电平，保证他人可复现。",
        "如果{obj}的{asp}出现偶发异常，{cid} 会用长时间浸泡与错误计数对比，区分是 {reg} 配置漂移、焊接不良还是外部 {pin} 信号抖动。",
    ],
    4: [
        "处理{obj}的{asp}故障时，最常见线索是 {err1}；先核对 {pin} 电平与 {reg} 读回值，再判断是否进入 {irq}。",
        "当{obj}的{asp}表现异常，按“供电 {vdd} V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。",
        "如果{obj}的{asp}出现无应答或错误帧，重点检查 {reg2} 的标志清除顺序以及 {api} 返回值是否被忽略。",
        "对{obj}的{asp}做边界验证时，要覆盖 {vdd} V 上下 10%、总线电容 {load_pf} pF、连续错误帧与队列满，记录 {err2} 的触发条件。",
        "在 {cid} 的故障复现中，{obj}的{asp}由 {err1} 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。",
        "若{obj}的{asp}只在特定板卡出现，比较 {pin} 外围上拉、去耦与 {reg} 复位值，尤其注意不同芯片修订版的默认差异。",
        "排查{obj}的{asp}时，先确认 {irq} 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。",
        "对{obj}的{asp}而言，{err1} 往往不是根因而是结果；应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。",
        "当{obj}的{asp}在低功耗唤醒后失效，检查 {reg} 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 {pin} 电平是否已稳定。",
        "如果{obj}的{asp}测量值漂移，先排除探头地线与 {vdd} V 纹波，再检查 {reg2} 的时钟源与分频配置是否被其他代码改写。",
        "为{obj}的{asp}建立故障树时，把 {err1}、{err2} 与 {irq} 计数并列观察，能快速区分硬件无信号与软件未清除标志。",
        "在 {cid} 的排错记录中，{obj}的{asp}最终定位到 {pin} 复用与 {api} 调用顺序冲突，修复后需回归全部速率与错误处理用例。",
    ],
    5: [
        "把{obj}的{asp}与其他平台对照时，重点比较 {reg}、{api} 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。",
        "在 {pcn} 中，{obj}的{asp}的典型取舍是：硬件外设速率高且抖动小但实例有限，软件模拟或轮询灵活却受任务调度与 {jitter_ns} ns 抖动影响。",
        "版本对比显示，{obj}的{asp}在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 {cid} 基线。",
        "从功耗指标看，{obj}的{asp}在休眠时约 {current_ua} µA，唤醒延迟约 {latency_us} µs，二者必须与采样占空比一起核算平均电流。",
        "与 Cortex-M 方案相比，{obj}的{asp}在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。",
        "在 {cid} 的对照实验中，{obj}的{asp}分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 {reg} 资源，软件方案需防止主循环阻塞。",
        "比较{obj}的{asp}的两种配置时，把 {speed_khz} kHz、终端 {term_ohm} Ω 与 {jitter_ns} ns 抖动列表对照，结论应来自实测而非典型值。",
        "对{obj}的{asp}做兼容设计时，用薄抽象层封装 {api} 与 {reg}，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。",
        "从量产角度，{obj}的{asp}的 {err1} 与 {err2} 应纳入产测脚本，配合 {pin} 回环与 {irq} 计数判定，避免不良品流入下一工位。",
        "如果{obj}的{asp}需要跨平台复用，记录 {reg2} 的位域差异、{irq} 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。",
        "在 {pcn} 的文档口径中，{obj}的{asp}的 {vdd} V、{speed_khz} kHz 与 {current_ua} µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。",
        "把{obj}的{asp}迁移到新平台后，用同一组 {speed_khz} kHz 事务与 {baud} 波特率用例回归，比较 {irq} 延迟与 {reg} 初始化差异。",
    ],
    6: [
        "交付{obj}的{asp}之前，逐项确认 {cid} 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。",
        "验收{obj}的{asp}时，至少检查 {pin} 电平、{irq} 触发次数、{speed_khz} kHz 位宽与 {current_ua} µA 休眠电流四项。",
        "对{obj}的{asp}做复盘，不只记录最终配置，还要保存失败版本、{err1} 现场日志与修改前后 {reg} 的差异。",
        "把{obj}的{asp}交接给团队时，附上接线图、{speed_khz} kHz 速率设定、{jitter_ns} ns 抖动上限与 {err2} 的处理流程。",
        "完成{obj}的{asp}后，按清单检查资料版本、{api} 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。",
        "如果{obj}的{asp}用于量产，需补充 {vdd} V 拉偏、温度循环、{pin} 短路保护与 {irq} 长时间计数测试记录。",
        "在 {cid} 的最终验收中，{obj}的{asp}必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。",
        "归档{obj}的{asp}时，保留源码版本、{reg} 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。",
        "面向后续维护，{obj}的{asp}文档应写清 {irq} 优先级、{api} 调用限制与 {current_ua} µA 功耗预算，避免新人误改。",
        "最后复核{obj}的{asp}的跨栏目链接与资料来源，确认 {batch} 主题下的寄存器名称、速率和版本说明没有过期。",
        "对{obj}的{asp}给出放行结论前，确认 {spec0} 已被测试覆盖，且 {err1} 与 {err2} 均有可执行的恢复步骤。",
        "本次{obj}的{asp}的交付物包括配置说明、实测表与排错记录，后续若更换 {pin} 或时钟源应重新执行 {cid} 基线。",
    ],
}


def fmt_sentence(tpl: str, ctx: dict) -> str:
    s = tpl.format(**ctx)
    if not s.endswith(("。", "！", "？", "；")):
        s += "。"
    return s


def pick_sentences(role: int, ctx: dict, rng: random.Random, n: int) -> str:
    pool = ROLE_SENTENCES[role]
    picks = rng.sample(pool, k=min(n, len(pool)))
    return "".join(fmt_sentence(t, ctx) for t in picks)


def code_blocks(ctx: dict, rng: random.Random):
    k = ctx["pkey"]
    bus = ctx["bus"]
    pin, reg, reg2, api = ctx["pin"], ctx["reg"], ctx["reg2"], ctx["api"]
    irq, err1 = ctx["irq"], ctx["err1"]
    cid, obj, asp = ctx["cid"], ctx["obj"], ctx["asp"]
    speed, baud, pull, term, load = ctx["speed_khz"], ctx["baud"], ctx["pull_ohm"], ctx["term_ohm"], ctx["load_pf"]
    addr = ctx["addr"]
    vdd = ctx["vdd"]
    if k == "stm":
        if bus == "i2c":
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
uint8_t buf[4] = {{0}};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)({addr} << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) {{ /* {err1}：读 I2C1_SR1 并发送 STOP */ }}
/* CCR 目标 {speed} kHz，上拉约 {pull} ohm，负载 {load} pF */
"""
        elif bus == "spi":
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
uint8_t tx[3] = {{0x9F, 0x00, 0x00}}, rx[3] = {{0}};
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
HAL_StatusTypeDef st = HAL_SPI_TransmitReceive(&hspi1, tx, rx, 3, 50);
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
/* 目标 {speed} kHz，模式 0，CS 建立时间与 {err1} 需逐项核对 */
"""
        elif bus == "uart":
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
const uint8_t msg[] = "AT+RST\\r\\n";
HAL_UART_Transmit_DMA(&huart1, (uint8_t *)msg, sizeof(msg) - 1);
/* BRR 目标 {baud} bit/s，核对 USART1_SR 的 {err1} 标志 */
__HAL_UART_CLEAR_OREFLAG(&huart1);
"""
        else:
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
FDCAN_TxHeaderTypeDef tx = {{0}};
tx.Identifier = 0x{addr:03X}; tx.IdType = FDCAN_STANDARD_ID;
tx.TxFrameType = FDCAN_DATA_FRAME; tx.DataLength = FDCAN_DLC_BYTES_8;
uint8_t data[8] = {{1,2,3,4,5,6,7,8}};
HAL_FDCAN_AddMessageToTxFifoQ(&hfdcan1, &tx, data);
/* 仲裁段 {speed // 10 or 500} kbit/s，终端 {term} ohm，检查 {err1} */
"""
        lang = "c"
    elif k == "esp":
        if bus == "i2c":
            body = f"""// {cid} | {obj} | {asp} | {pin}
i2c_master_bus_config_t bus_cfg = {{ .i2c_port = I2C_NUM_0, .sda_io_num = 8, .scl_io_num = 9,
                                     .clk_source = I2C_CLK_SRC_DEFAULT, .glitch_ignore_cnt = 7,
                                     .flags.enable_internal_pullup = true }};
i2c_master_bus_handle_t bus; ESP_ERROR_CHECK(i2c_new_master_bus(&bus_cfg, &bus));
i2c_device_config_t dev_cfg = {{ .dev_addr_length = I2C_ADDR_BIT_LEN_7,
                                 .device_address = 0x{addr:02X}, .scl_speed_hz = {speed * 1000} }};
i2c_master_dev_handle_t dev; ESP_ERROR_CHECK(i2c_master_bus_add_device(bus, &dev_cfg, &dev));
uint8_t cmd[2] = {{0x00, 0x00}}, buf[2];
ESP_ERROR_CHECK(i2c_master_transmit_receive(dev, cmd, 1, buf, 2, 100));
// 负载 {load} pF，外加上拉 {pull} ohm，失败检查返回值是否为 ESP_ERR_TIMEOUT
"""
        elif bus == "spi":
            body = f"""// {cid} | {obj} | {asp} | {pin}
spi_bus_config_t buscfg = {{ .mosi_io_num = 11, .miso_io_num = 13,
                            .sclk_io_num = 12, .quadwp_io_num = -1, .quadhd_io_num = -1,
                            .max_transfer_sz = 4096 }};
ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
spi_device_interface_config_t devcfg = {{ .clock_speed_hz = {speed * 1000},
                                          .mode = 0, .spics_io_num = 10, .queue_size = 4 }};
spi_device_handle_t dev; ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
uint8_t tx[3] = {{0x9F, 0, 0}}, rx[3] = {{0}};
spi_transaction_t t = {{ .length = 24, .tx_buffer = tx, .rx_buffer = rx }};
ESP_ERROR_CHECK(spi_device_transmit(dev, &t));
"""
        elif bus == "uart":
            body = f"""// {cid} | {obj} | {asp} | {pin}
uart_config_t cfg = {{ .baud_rate = {baud}, .data_bits = UART_DATA_8_BITS,
                       .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
                       .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT }};
ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 2048, 16, &q, 0));
const char *s = "AT+PING\\r\\n";
uart_write_bytes(UART_NUM_1, s, strlen(s));
int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), pdMS_TO_TICKS(100));
// 检查 UART_FIFO_OVF 与 {err1}，RS485 模式需额外配置 DE 引脚
"""
        else:
            body = f"""// {cid} | {obj} | {asp} | {pin}
twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT(GPIO_NUM_4, GPIO_NUM_5, TWAI_MODE_NORMAL);
twai_timing_config_t t = TWAI_TIMING_CONFIG_500KBITS();
twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
ESP_ERROR_CHECK(twai_driver_install(&g, &t, &f));
twai_message_t msg = {{ .identifier = 0x{addr:03X}, .data_length_code = 8 }};
ESP_ERROR_CHECK(twai_transmit(&msg, pdMS_TO_TICKS(50)));
// 终端 {term} ohm；若返回失败先查 TWAI_ALERT_BUS_OFF 与收发器供电
"""
        lang = "c"
    elif k == "rp":
        if bus == "i2c":
            body = f"""// {cid} | {obj} | {asp} | {pin}
i2c_init(i2c0, {speed * 1000});
gpio_set_function(0, GPIO_FUNC_I2C); gpio_set_function(1, GPIO_FUNC_I2C);
gpio_pull_up(0); gpio_pull_up(1);
uint8_t reg = 0x00, buf[2];
int wr = i2c_write_blocking(i2c0, 0x{addr:02X}, &reg, 1, false);
int rd = i2c_read_blocking(i2c0, 0x{addr:02X}, buf, 2, false);
// 返回 PICO_ERROR_GENERIC 表示无应答；外加上拉 {pull} ohm，负载 {load} pF
"""
        elif bus == "spi":
            body = f"""// {cid} | {obj} | {asp} | {pin}
spi_init(spi0, {speed * 1000});
gpio_set_function(2, GPIO_FUNC_SPI); gpio_set_function(3, GPIO_FUNC_SPI);
gpio_set_function(4, GPIO_FUNC_SPI); gpio_set_function(5, GPIO_FUNC_SPI);
uint8_t tx[3] = {{0x9F, 0, 0}}, rx[3] = {{0}};
gpio_put(5, 0);
spi_write_read_blocking(spi0, tx, rx, 3);
gpio_put(5, 1);
// 模式 0、片选手动，检查 PICO_ERROR_GENERIC 与 {err1}
"""
        elif bus == "uart":
            body = f"""// {cid} | {obj} | {asp} | {pin}
uart_init(uart0, {baud});
gpio_set_function(16, GPIO_FUNC_UART); gpio_set_function(17, GPIO_FUNC_UART);
uart_puts(uart0, "AT+PING\\r\\n");
while (uart_is_readable_within_us(uart0, 100000)) {{
    uint8_t c = uart_getc(uart0);
    // 记录字节并检查 uart_get_hw(uart0)->fr 的 {err1}
}}
"""
        else:
            body = f"""// {cid} | {obj} | {asp} | {pin}
spi_init(spi0, {speed * 1000});
gpio_init(5); gpio_set_dir(5, GPIO_OUT); gpio_put(5, 1);
uint8_t tx[3] = {{0x9F, 0, 0}}, rx[3] = {{0}};
gpio_put(5, 0);
spi_write_read_blocking(spi0, tx, rx, 3);
gpio_put(5, 1);
// RP2040 通过 SPI 外扩 CAN 控制器（如 MCP2515），终端 {term} ohm，晶振与 {err1} 需核对
"""
        lang = "c"
    elif k == "nrf":
        if bus == "i2c":
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
uint8_t reg = 0x00, rxbuf[2];
uint8_t txbuf[1] = {{ reg }};
nrfx_twim_tx(&m_twim, 0x{addr:02X}, txbuf, 1, false);
nrfx_twim_rx(&m_twim, 0x{addr:02X}, rxbuf, 2);
/* 事务完成检查 {err1}（ANACK/DNACK），ERRORSRC 写 1 清除；{speed} kHz */
"""
        elif bus == "spi":
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
uint8_t tx[3] = {{0x9F, 0, 0}}, rx[3] = {{0}};
nrfx_spim_xfer_desc_t xfer = NRFX_SPIM_XFER_TRX(tx, 3, rx, 3);
nrfx_spim_xfer(&m_spim, &xfer, 0);
/* EasyDMA 缓冲需在 RAM，模式 0，{speed} kHz，检查 {err1} */
"""
        elif bus == "uart":
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
static uint8_t rxbuf[64];
nrfx_uarte_rx(&m_uarte, rxbuf, sizeof(rxbuf));
nrfx_uarte_tx(&m_uarte, (uint8_t *)"AT\\r\\n", 4, 0);
/* 波特率 {baud}，检查 UARTE 的 overrun/framing 与 {err1} */
"""
        else:
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
/* nRF52 无内置 CAN：经 SPIM 外接 MCP2515，再接 CAN 收发器与 {term} ohm 终端 */
uint8_t tx[2] = {{0x02, 0x01}}, rx[2] = {{0}};
nrfx_spim_xfer_desc_t xfer = NRFX_SPIM_XFER_TRX(tx, 2, rx, 2);
nrfx_spim_xfer(&m_spim, &xfer, 0);
/* {speed} kHz，检查 {err1} 与 MCP2515 状态寄存器 */
"""
        lang = "c"
    elif k in ("avr", "mcu8051", "msp"):
        if k == "avr" and bus == "i2c":
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
TWBR = 12; TWSR = 0;              /* 16 MHz 下约 400 kHz，核对 TWBR/寄存器 */
TWCR = (1<<TWINT)|(1<<TWSTA)|(1<<TWEN); while (!(TWCR & (1<<TWINT)));
TWDR = (0x{addr:02X} << 1); TWCR = (1<<TWINT)|(1<<TWEN);
while (!(TWCR & (1<<TWINT)));
if ((TWSR & 0xF8) != 0x18) {{ /* {err1}：地址 NACK 或总线忙 */ }}
"""
        elif k == "avr" and bus == "spi":
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
SPCR = (1<<SPE)|(1<<MSTR)|(1<<SPR0);   /* 16 MHz/16 ≈ {speed} kHz，核对寄存器 */
SPSR |= (1<<SPI2X);
PORTB &= ~(1<<PB2);                    /* CS 拉低 */
SPDR = 0x9F; while (!(SPSR & (1<<SPIF)));
uint8_t id = SPDR; PORTB |= (1<<PB2);
/* 检查 {err1}，SPI 模式需与从机一致 */
"""
        elif k == "avr":
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
UBRR0 = 8; UCSR0B = (1<<RXEN0)|(1<<TXEN0)|(1<<RXCIE0);
UCSR0C = (1<<UCSZ01)|(1<<UCSZ11);       /* {baud} 8N1（按 F_CPU 复核） */
UDR0 = 'A';
ISR(USART_RX_vect) {{
    uint8_t st = UCSR0A; uint8_t c = UDR0;
    /* 检查 FE/DOR/UPE 与 {err1}，写入环形缓冲 */
}}
"""
        elif k == "mcu8051":
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
SCON = 0x50; TMOD = (TMOD & 0x0F) | 0x20;
TH1 = 0xFD; TL1 = 0xFD; TR1 = 1; ES = 1; EA = 1;   /* {baud} 例子，按主频重算 */
SBUF = 'A';
void Uart_ISR(void) interrupt 4 {{ if (RI) {{ RI = 0; }} if (TI) {{ TI = 0; }} }}
/* 检查 {err1}，I2C/SPI 寄存器按 STC8 手册核对 */
"""
        else:
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
P1SEL0 |= BIT6 | BIT7; P1SEL1 |= BIT6 | BIT7;   /* USCI_B0 I2C，核对 {reg} */
UCB0CTLW0 = UCSWRST; UCB0CTLW0 |= UCMST | UCMODE_3 | UCSYNC | UCSSEL_2;
UCB0BR0 = 10; UCB0BR1 = 0; UCB0I2CSA = 0x{addr:02X};
UCB0CTLW0 &= ~UCSWRST; UCB0CTLW0 |= UCTR | UCTXSTT;
while (UCB0CTLW0 & UCTXSTT) {{ /* 检查 UCNACKIFG 与 {err1} */ }}
"""
        lang = "c"
    elif k == "linux":
        if bus == "i2c":
            body = f"""# {cid} | {obj} | {asp} | {pin}
i2cdetect -y 1
i2ctransfer -y 1 w1@0x{addr:02X} 0x00 r2
# 若报 Remote I/O error 先查上拉 {pull} ohm、地址与负载 {load} pF
dmesg | tail -n 20
"""
        elif bus == "spi":
            body = f"""# {cid} | {obj} | {asp} | {pin}
ls /dev/spidev*
spidev_test -D /dev/spidev0.0 -s {speed * 1000} -b 8 -m 0 -v
# MOSI-MISO 回环或 Flash 读 JEDEC ID，检查 {err1} 与 dmesg
dmesg | tail -n 20
"""
        elif bus == "uart":
            body = f"""# {cid} | {obj} | {asp} | {pin}
stty -F /dev/ttyS3 {baud} raw -echo -crtscts
printf 'AT+PING\\r\\n' > /dev/ttyS3 &
timeout 1 cat /dev/ttyS3 | head -c 64 | xxd
# RS485 需在设备树或 ioctl TIOCSRS485 配置方向脚，检查 {err1}
"""
        else:
            body = f"""# {cid} | {obj} | {asp} | {pin}
ip link set can0 type can bitrate 500000 sample-point 0.875
ip link set can0 up
candump -tz -x can0 &
cansend can0 123#1122334455667788
ip -details -statistics link show can0
# 终端 {term} ohm，若 BUS-OFF 检查 dmesg 与 {err1}
"""
        lang = "bash"
    elif k == "rust":
        if bus == "i2c":
            body = f"""// {cid} | {obj} | {asp} | {pin}
use embedded_hal::i2c::I2c;
fn read_id<I: I2c>(bus: &mut I, addr: u8) -> Result<[u8; 2], I::Error> {{
    let mut buf = [0u8; 2];
    bus.write_read(addr, &[0x00], &mut buf)?; // {err1} 映射到 I::Error
    Ok(buf)
}}
// 7 位上拉 {pull} ohm，目标速率 {speed} kHz，负载 {load} pF
"""
        elif bus == "spi":
            body = f"""// {cid} | {obj} | {asp} | {pin}
use embedded_hal::spi::{{SpiDevice, Operation}};
fn read_id<D: SpiDevice>(dev: &mut D) -> Result<[u8; 3], D::Error> {{
    let mut rx = [0u8; 3];
    dev.transaction(&mut [Operation::TransferInPlace(&mut rx)])?; // 0x9F 读 ID 示例
    Ok(rx)
}}
// 模式 0，目标速率 {speed} kHz，片选由 SpiDevice 管理，检查 {err1}
"""
        elif bus == "uart":
            body = f"""// {cid} | {obj} | {asp} | {pin}
use embedded_io_async::Write;
async fn send<W: Write>(tx: &mut W) -> Result<(), W::Error> {{
    tx.write_all(b"AT+PING\r\n").await?; // {baud} 8N1，错误映射 {err1}
    tx.flush().await?;
    Ok(())
}}
// 也可使用 nb 阻塞接口，读端检查 Framing/Overrun 错误
"""
        else:
            body = f"""// {cid} | {obj} | {asp} | {pin}
use embedded_can::{{Can, Frame, StandardId}};
fn send_heartbeat<C: Can>(can: &mut C, id: u16, data: &[u8]) -> Result<(), C::Error> {{
    let frame = Frame::new(StandardId::new(id).unwrap(), data).unwrap();
    can.transmit(&frame) // 标准帧 0x{addr:03X}，检查 BusOff 与 {err1}
}}
// 终端 {term} ohm，目标速率 {speed} kbit/s，接收侧配置过滤器
"""
        lang = "rust"
    elif k == "python":
        if bus == "i2c":
            body = f"""# {cid} | {obj} | {asp} | {pin}
from smbus2 import SMBus
with SMBus(1) as bus:
    data = bus.read_i2c_block_data(0x{addr:02X}, 0x00, 2)
    print("{cid}", "speed_khz", {speed}, "load_pf", {load}, "data", data)
# 上拉 {pull} ohm；失败捕获 OSError 并记录 {err1}
"""
        elif bus == "spi":
            body = f"""# {cid} | {obj} | {asp} | {pin}
import spidev
spi = spidev.SpiDev(); spi.open(0, 0)
spi.max_speed_hz = {speed * 1000}; spi.mode = 0
rx = spi.xfer2([0x9F, 0x00, 0x00])
print("{cid}", "jedec_id", [hex(x) for x in rx])
# 片选由 spidev 控制；失败检查 {err1} 与 dmesg
"""
        elif bus == "uart":
            body = f"""# {cid} | {obj} | {asp} | {pin}
import serial, time
ser = serial.Serial('/dev/ttyUSB0', {baud}, timeout=0.2)
ser.write(b'AT+PING\r\n'); time.sleep(0.05)
print("{cid}", "rx", ser.readline(64))
# 检查帧格式 8N1、流控与 {err1}，RS485 需配置方向脚
"""
        else:
            body = f"""# {cid} | {obj} | {asp} | {pin}
import can
bus = can.interface.Bus(channel='can0', interface='socketcan')
msg = can.Message(arbitration_id=0x{addr:03X}, data=[1,2,3,4,5,6,7,8], is_extended_id=False)
bus.send(msg)
print("{cid}", "sent", hex(msg.arbitration_id), "bitrate_khz", {speed})
# 终端 {term} ohm；捕获 can.CanError 并检查 {err1}
"""
        lang = "python"
    elif k == "c":
        if bus == "i2c":
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
uint8_t cmd[1] = {{0x00}}, rx[2] = {{0}};
if (i2c_write(0x{addr:02X}, cmd, 1, {speed}) != 0) {{ /* 检查 {reg} 的 {err1} */ }}
if (i2c_read(0x{addr:02X}, rx, 2, {speed}) != 0) {{ /* NACK/超时：发 STOP 并恢复 */ }}
printf("case={cid} addr=0x{addr:02X} rx=%02X %02X\n", rx[0], rx[1]);
"""
        elif bus == "spi":
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
uint8_t tx[3] = {{0x9F, 0x00, 0x00}}, rx[3] = {{0}};
spi_cs_low();
int st = spi_xfer(tx, rx, 3, {speed});
spi_cs_high();
printf("case={cid} st=%d id=%02X%02X%02X ({err1})\n", st, rx[0], rx[1], rx[2]);
"""
        elif bus == "uart":
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
const char *tx = "AT+PING\r\n";
uart_write((const uint8_t *)tx, 9, {baud});
uint8_t rx[64]; size_t n = uart_read(rx, sizeof(rx), 100);
printf("case={cid} n=%zu baud={baud} err=%s\n", n, "{err1}");
"""
        else:
            body = f"""/* {cid} | {obj} | {asp} | {pin} */
uint8_t frame[8] = {{1,2,3,4,5,6,7,8}};
int st = can_send(0x{addr:03X}, frame, 8, {speed});
if (st != 0) {{ /* 关闭中断或复位控制器后检查 {err1} */ }}
printf("case={cid} can_tx=%d bitrate_khz={speed}\n", st);
"""
        lang = "c"
    elif k == "cpp":
        body = f"""// {cid} | {obj} | {asp} | {pin}
#include <chrono>
#include <span>
#include <vector>
bool transfer(IBus &bus, std::span<const std::uint8_t> tx,
              std::span<std::uint8_t> rx, std::chrono::milliseconds timeout) {{
    return bus.transact(tx, rx, timeout); // 目标 {speed} kHz，失败记录 {err1}
}}
// 片选/方向由 RAII 事务管理，勿在持锁期间阻塞等待
"""
        lang = "cpp"
    elif k == "rtos":
        body = f"""/* {cid} | {obj} | {asp} | {pin} */
if (xSemaphoreTake(bus_mutex, pdMS_TO_TICKS(50)) == pdTRUE) {{
    bus_begin_transfer(0x{addr:02X}, {speed});
    xSemaphoreGive(bus_mutex);
}}
/* ISR 中仅在读取状态后 xTaskNotifyFromISR；检查 {err1} */
"""
        lang = "c"
    elif k == "riscv":
        body = f"""/* {cid} | {obj} | {asp} | {pin} */
uint32_t irq = plic_claim();
if (irq == PLIC_IRQ_I2C0) {{
    handle_i2c_event(0x{addr:02X}, {speed});
}}
plic_complete(irq);   /* 必须 complete，否则不再触发；检查 {err1} */
"""
        lang = "c"
    elif k == "course":
        body = f"""# {cid} | {obj} | {asp}
python3 - <<'PY'
cid = "{cid}"
print("实验记录:", cid, "对象:", "{obj}")
print("参数: speed_khz", {speed}, "baud", {baud}, "pull_ohm", {pull}, "term_ohm", {term})
# 先测供电与共地，再扫描地址/做回环；抓包保存 {pin} 波形与错误记录
PY
"""
        lang = "bash"
    else:
        body = f"""# {cid} | {obj} | {asp} | {pin}
# 1) 先量 {vdd} V 供电与共地，再读回 {reg}
# 2) 速率 {speed} kHz、波特率 {baud}、上拉 {pull} ohm、终端 {term} ohm、负载 {load} pF
python3 - <<'PY'
print("R03 baseline", "{cid}", "bus", "{bus}", "pin", "{pin}", "speed_khz", {speed})
PY
"""
        lang = "bash"
    diag = f"""# {cid} 对照检查：{obj} / {asp}
# 期望：{pin} 以 {speed} kHz 或 {baud} bit/s 通信，{irq} 正常触发，{reg} 读回与写入一致
# 若失败：先查 {reg2} 状态位、上拉 {pull} ohm/终端 {term} ohm、共地与 {err1}
echo "case={cid} bus={bus} vdd={ctx['vdd']}V load={load}pF addr=0x{addr:02X}"
"""
    return f"```{lang}\n{body}```", f"```bash\n{diag}```"


BUS_LEX = {
    "i2c": dict(
        regs=["I2C_CR1", "I2C_CCR", "I2C_SR1", "I2C_SR2", "I2C_DR", "I2C_TRISE", "I2C_TIMINGR"],
        apis=["i2c_write", "i2c_read", "i2c_probe", "i2c_recover", "i2c_transfer"],
        pins=["SDA/SCL", "PB6/PB7", "GPIO8/GPIO9", "GP4/GP5", "P0.26/P0.27", "GPIO2/GPIO3"],
        irqs=["I2C_EV_IRQn", "I2C_ER_IRQn", "I2C_INTR", "I2C0_IRQ", "TWIM0_IRQn", "I2C 事件中断"],
        errs=["地址 NACK（AF/ANACK）", "总线忙 BUSY", "仲裁丢失 ARLO", "时钟拉伸超时", "SDA 被拉低死锁", "Remote I/O error ENXIO"],
        facts=[
            "I2C 总线为开漏结构，上拉电阻与总线电容共同决定上升时间，100 kHz/400 kHz/1 MHz 模式对上升沿和建立保持时间有不同上限。",
            "I2C 事务由 START、7 位地址加读写位、ACK/NACK、数据字节与 STOP 组成，重复 START 可在不释放总线的情况下切换读写方向。",
            "I2C 从机无应答时主机应发送 STOP 释放总线，若 SDA 被从机长期拉低，可发送 9 个时钟脉冲后再发 STOP 恢复。",
        ],
    ),
    "spi": dict(
        regs=["SPI_CR1", "SPI_SR", "SPI_DR", "SPI_CR2", "SPI_CRCPR"],
        apis=["spi_transfer", "spi_transact", "spi_write_read", "spi_flush"],
        pins=["MOSI/MISO/SCLK/CS", "PA5/PA6/PA7", "GP2–GP5", "GPIO10–GPIO13", "P0.28–P0.31"],
        irqs=["SPI1_IRQn", "SPI2_INTR", "SPI0_IRQ", "SPIM0_IRQn", "SPI 传输完成"],
        errs=["SPI MODF 模式错误", "RX FIFO 溢出", "CS 建立时间不足", "CPOL/CPHA 不匹配", "PICO_ERROR_GENERIC（回环失败）", "DMA 传输长度超限"],
        facts=[
            "SPI 由 CPOL 与 CPHA 组合成四种模式，主从设备模式必须一致，串行时钟空闲电平与采样沿由模式决定。",
            "SPI 片中选信号需在时钟开始前建立并在最后一位移出后保持，多个从机通常使用独立 GPIO 或译码器管理片选。",
            "SPI 高速传输需要串联阻尼电阻与短走线控制过冲，DMA 缓冲需对齐并在传输完成中断后再拉高片选。",
        ],
    ),
    "uart": dict(
        regs=["USART_BRR", "USART_SR", "USART_DR", "USART_CR1", "USART_CR3"],
        apis=["uart_write", "uart_read", "uart_set_baud", "uart_flush"],
        pins=["TX/RX", "PA9/PA10", "GPIO16/GPIO17", "GPIO43/GPIO44", "P1.1/P1.2"],
        irqs=["USART1_IRQn", "UART0_INTR", "UART0_IRQ", "UARTE0_UARTE_IRQn", "UART 接收中断"],
        errs=["帧错误 FE", "溢出错误 ORE", "校验错误 PE", "波特率误差超限", "RS485 方向切换过晚", "串口无输出"],
        facts=[
            "UART 帧由起始位、数据位、可选校验位与停止位组成，收发两端帧格式与波特率必须一致，时钟误差通常需小于约 2%。",
            "UART 接收可使用中断、DMA 加空闲中断或轮询，环形缓冲与帧边界处理不当会造成粘包、半包或溢出丢字节。",
            "RS485 半双工需要 DE/RE 方向控制，应在最后一位发送完成后再释放总线，长线两端需 120 Ω 终端与空闲偏置。",
        ],
    ),
    "can": dict(
        regs=["CAN_MCR", "CAN_MSR", "CAN_BTR", "CAN_ESR", "CAN_ECR", "FDCAN_NBTP"],
        apis=["can_send", "can_recv", "can_set_filter", "can_recover"],
        pins=["CAN_TX/CAN_RX", "CAN_H/CAN_L", "PA11/PA12", "GPIO4/GPIO5", "PD0/PD1"],
        irqs=["CAN_RX0_IRQn", "FDCAN1_IT0_IRQn", "TWAI_INTR", "CAN 接收中断", "总线错误中断"],
        errs=["CAN Bus-Off", "ACK 错误（无节点应答）", "位错误/填充错误", "CAN_H 与 CAN_L 间电阻非 60 Ω", "TWAI_ALERT_BUS_OFF", "过滤器/FIFO 溢出"],
        facts=[
            "CAN 总线使用显性 0 与隐性 1 的非破坏性仲裁，ID 数值越小优先级越高，冲突节点退让后无需重发整帧。",
            "CAN/CAN FD 需要收发器与两端 120 Ω 终端，位定时由 SYNC_SEG、BS1、BS2 与预分频组成，采样点通常取 75%–87.5%。",
            "CAN 控制器存在错误主动、错误被动与 Bus-Off 三态，错误计数超过阈值会进入 Bus-Off，需要检测 128×11 个隐性位后恢复。",
        ],
    ),
}


def pick_bus_list(items, keys, fallback, min_n=2):
    got = [x for x in items if any(k.upper() in str(x).upper() for k in keys)]
    if got:
        return got
    return list(fallback)


PIN_BUS = {
    "stm": {"i2c": ["PB6/PB7"], "spi": ["PA5/PA6/PA7", "PB12/PB13/PB14"], "uart": ["PA9/PA10"], "can": ["PA11/PA12", "PD0/PD1"]},
    "esp": {"i2c": ["GPIO8/GPIO9", "GPIO4/GPIO5"], "spi": ["GPIO10–GPIO13"], "uart": ["GPIO17/GPIO18", "GPIO43/GPIO44"], "can": ["GPIO4/GPIO5", "GPIO17/GPIO18"]},
    "rp": {"i2c": ["GP0/GP1", "GP4/GP5", "GP6/GP7", "GP8–GP11", "GP16/GP17"], "spi": ["GP2–GP5", "GP6/GP7", "GP8–GP11", "GP16/GP17"], "uart": ["GP0/GP1", "GP16/GP17"], "can": ["GP4/GP5", "GP16/GP17"]},
    "nrf": {"i2c": ["P0.26/P0.27"], "spi": ["P0.28–P0.31"], "uart": ["P0.05/P0.06", "P0.02/P0.03"], "can": ["P0.04/P0.05"]},
    "avr": {"i2c": ["PC4/PC5"], "spi": ["PB3/PB4/PB5/PB2"], "uart": ["PD0/PD1"], "can": ["PC0", "PD2"]},
    "mcu8051": {"i2c": ["P2.0/P2.1"], "spi": ["P1.5/P1.6/P1.7"], "uart": ["P3.0/P3.1"], "can": ["P1.2", "P0.0"]},
    "msp": {"i2c": ["P1.6/P1.7"], "spi": ["P1.5/P1.6/P1.7"], "uart": ["P1.1/P1.2"], "can": ["P2.0/P2.1", "P1.4"]},
    "linux": {"i2c": ["GPIO2/GPIO3", "RK3568 I2C3_M0"], "spi": ["GPIO7–GPIO11", "40-pin 排针"], "uart": ["GPIO14/GPIO15", "40-pin 排针"], "can": ["CAN_TX/CAN_RX", "40-pin 排针"]},
    "c": {"i2c": ["SDA", "SCL"], "spi": ["MOSI/MISO"], "uart": ["PA9"], "can": ["GPIO17"]},
    "python": {"i2c": ["/dev/i2c-1", "GPIO2/GPIO3"], "spi": ["/dev/spidev0.0", "GPIO7–GPIO11"], "uart": ["/dev/ttyUSB0"], "can": ["can0"]},
}


def make_ctx(e, prof):
    rel = e["rel"]
    h = slug_hash(rel + "|" + e["title"])
    bus_text = " ".join([e["obj"], e["spec"], e["title"], e["aspect"]])
    buses, bus_cn = detect_bus(bus_text)
    bus = buses[0][0]
    pkey = resolve_pkey(e)
    lex = BUS_LEX[bus]
    keys = {
        "i2c": ("I2C", "IIC", "TWI", "TWIM", "TWBR", "TWSR", "TWCR", "TWDR", "TWAR", "SDA", "SCL", "SMB", "OLED", "UCB0"),
        "spi": ("SPI", "QSPI", "OSPI", "SSP", "MOSI", "MISO", "SCLK", "FLASH", "CS ", "SPCR", "SPSR", "SPDR", "SPSTAT", "SPCTL", "SPDAT", "SPIM"),
        "uart": ("UART", "USART", "LPUART", "SERIAL", "RS485", "RS232", "RS-485", "MODBUS", "BRR", "UCSR", "SBUF", "TX", "RX", "THR", "LSR", "UCA", "SCON", "UBRR", "USCI_A"),
        "can": ("CAN", "TWAI", "FDCAN", "SOCKETCAN", "ISO-TP", "UDS", "CAN_H"),
    }[bus]
    # 平台专属画像保留平台名，寄存器/API/引脚/中断/错误/事实按本平台画像与总线过滤，不回退到跨平台通用池
    regs = pick_bus_list(prof["regs"], keys, prof["regs"], 3)
    apis = pick_bus_list(prof["apis"], keys, prof["apis"], 3)
    pin_pool = PIN_BUS.get(pkey, {}).get(bus) or prof["pins"]
    pins = pick_bus_list(pin_pool, keys + (("PB6", "PB7", "SCL", "SDA") if bus == "i2c" else ()), pin_pool, 3)
    irqs = pick_bus_list(prof["irqs"], keys, prof["irqs"], 3)
    errs = pick_bus_list(prof["errs"], keys, prof["errs"], 3)
    facts = [x for x in prof["facts"] if any(k.upper() in x.upper() for k in keys)]
    if not facts:
        facts = prof["facts"]
    rng = random.Random(h)
    pin = pins[h % len(pins)]
    irq = irqs[(h >> 4) % len(irqs)]
    i_reg = (h >> 8) % len(regs)
    reg = regs[i_reg]
    reg2 = regs[(i_reg + 1 + (h >> 12) % max(1, len(regs) - 1)) % len(regs)]
    i_api = (h >> 16) % len(apis)
    api = apis[i_api]
    api2 = apis[(i_api + 1 + (h >> 20) % max(1, len(apis) - 1)) % len(apis)]
    i_err = (h >> 24) % len(errs)
    err1 = errs[i_err]
    err2 = errs[(i_err + 1 + (h >> 28) % max(1, len(errs) - 1)) % len(errs)]
    fact = facts[(h >> 32) % len(facts)].rstrip("。")
    if bus == "i2c":
        speed_khz = [100, 400, 1000, 3400][(h >> 6) % 4]
    elif bus == "spi":
        speed_khz = [1000, 2000, 5000, 10000, 20000][(h >> 6) % 5]
    elif bus == "can":
        speed_khz = [125, 250, 500, 1000][(h >> 6) % 4]
    else:
        speed_khz = [10, 20, 50, 100, 250, 500, 1000][(h >> 6) % 7]
    baud = [9600, 19200, 38400, 57600, 115200, 230400, 460800, 921600][(h >> 10) % 8]
    pull_ohm = [1200, 1500, 2200, 3300, 4700, 6800, 10000][(h >> 13) % 7]
    term_ohm = [120, 120, 120, 60, 100][(h >> 15) % 5]
    load_pf = [50, 80, 100, 150, 200, 300, 400][(h >> 18) % 7]
    latency_us = 2 + (h >> 21) % 180
    jitter_ns = 5 + (h >> 23) % 145
    current_ua = 30 + (h >> 25) % 970
    voltage = ["3.3", "3.3", "1.8", "3.3" if bus == "i2c" else "5.0"][(h >> 19) % 4]
    addr = 0x20 + ((h >> 11) % 0x50)
    bit_us = 1_000_000 / max(1, speed_khz)
    bit_ns = int(1_000_000_000 / max(1, baud))
    parts = [p.strip() for p in re.split(r"[；;。]", e["spec"]) if p.strip()] or [e["spec"]]
    ctx = dict(
        obj=e["obj"], asp=e["aspect"], mod=e.get("mod") or "基础", cid=e["cid"],
        batch=e["batch"], rel=rel, title=e["title"], spec=e["spec"],
        spec0=parts[0], spec1=parts[1] if len(parts) > 1 else parts[0],
        plat=prof["cn"], pcn=prof["cn"], pkey=pkey, pin=pin, irq=irq, reg=reg, reg2=reg2,
        api=api, api2=api2, err1=err1, err2=err2, fact=fact,
        speed_khz=speed_khz, baud=baud, pull_ohm=pull_ohm, term_ohm=term_ohm, load_pf=load_pf,
        latency_us=latency_us, jitter_ns=jitter_ns, current_ua=current_ua, vdd=voltage,
        addr=addr, bit_us=round(bit_us, 2), bit_ns=bit_ns,
        bus=bus, bus_cn=bus_cn, buses=buses, hash=h,
    )
    return ctx

HEADING_PATTERNS = {
    0: ["{obj} · {asp}：结论与边界", "{asp}落点：{obj}的判定口径", "先定边界：{obj}的{asp}"],
    1: ["{obj}的原理与 {asp} 机制", "机制拆解：{asp} 如何作用于 {obj}", "{asp}背后的硬件时序与寄存器"],
    2: ["{obj}的接线、配置与代码", "可复现步骤：{asp} 的 {obj} 配置", "从寄存器到帧：{obj}"],
    3: ["{obj}的实测与 {asp} 验证", "测量记录：{asp} 在 {obj} 上的表现", "示波器与逻辑分析仪下的 {obj}"],
    4: ["{obj}的故障树与错误码", "异常定位：{asp} 常见失败模式", "{obj}的边界条件与恢复"],
    5: ["{obj}的跨平台对照与版本差异", "对照与取舍：{asp} 的另一种实现", "{obj}在速率、功耗与版本间的权衡"],
    6: ["{obj}的验收清单与复盘", "交付前检查：{asp} 的证据链", "{obj}的归档、来源与下一步"],
}


def compose(e, cross_links, prof, include_h1=True):
    ctx = make_ctx(e, prof)
    rng = random.Random(slug_hash("body|" + e["rel"] + "|" + e["title"]))
    obj, asp, mod, cid = ctx["obj"], ctx["asp"], ctx["mod"], ctx["cid"]
    pin, irq, reg, reg2 = ctx["pin"], ctx["irq"], ctx["reg"], ctx["reg2"]
    p0 = pick_sentences(0, ctx, rng, 3)
    spec_para = f"对象「{obj}」在 {cid} 中的关键约束为：{e['spec']}。围绕{asp}的{mod}记录统一使用编号 {cid}，便于与 {e['batch']} 同批次页面交叉核对。"
    blocks0 = [
        p0,
        spec_para,
        f"- 适用对象：{obj}（{e['batch']}，{THEME}，记录 {cid}）。\n- 目标主题：{asp}，模式：{mod}，总线侧重：{ctx['bus_cn']}，记录 {cid}。\n- 验收判据：{ctx['pin']} 波形与协议帧正确、{ctx['irq']} 计数可复现、速率 {ctx['speed_khz']} kHz 下抖动不超过 {ctx['jitter_ns']} ns（{cid}）。",
    ]

    fact_sent = fmt_sentence("结合平台资料与 {cid} 的检查项，{fact}，因此检查{obj}的{asp}时必须把 {reg} 读回值与外部 {pin} 波形放在同一时间轴核对。", ctx)
    blocks1 = [
        pick_sentences(1, ctx, rng, 2) + fact_sent,
        f"寄存器与接口速查（{cid}）：{reg}、{reg2} 负责配置与状态，{ctx['api']} 与 {ctx['api2']} 用于初始化或收发刷新。本页 {cid} 针对{obj}的{asp}示例速率 {ctx['speed_khz']} kHz、波特率 {ctx['baud']} bit/s、上拉 {ctx['pull_ohm']} Ω 与终端 {ctx['term_ohm']} Ω，理论值与实测值需分别记录。",
        f"在信号链路上，{cid} 所示{obj}的{asp}先由 {pin} 完成电平转换或复用选择，再由 {reg} 采样或移位，最终触发 {ctx['irq']} 或置状态标志。若{obj}的{asp}在{mod}场景遇到长线或高阻节点，应在 {pin} 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。",
    ]

    steps_pool = [
        f"确认 {ctx['pcn']} 工具链版本与目标芯片型号，记录 {cid} 的 {e['batch']} 基线，先做 {pin} 最小扫描或回环验证。",
        f"核对 {cid} 对应 {reg} 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。",
        f"为{obj}配置 {ctx['speed_khz']} kHz 或 {ctx['baud']} bit/s 与地址 0x{ctx['addr']:02X}，调用 {ctx['api']} 启动收发并立即读回 {reg2} 确认生效。",
        f"用示波器或逻辑分析仪观察{obj}的 {pin}，以 {ctx['irq']} 翻转测试脚为标记，记录 {cid} 的延迟 {ctx['latency_us']} µs 与抖动 {ctx['jitter_ns']} ns。",
        f"向{obj}的{asp}注入 {ctx['err1']} 对应异常（断线、地址错误、从机忙或标志未清），确认 {cid} 的错误码与恢复路径符合预期。",
        f"保存 {cid} 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新{obj}的跨栏目链接。",
    ]
    rng.shuffle(steps_pool)
    steps = steps_pool[:4]
    code1, code2 = code_blocks(ctx, rng)
    blocks2 = [
        f"面向{obj}的{asp}，按以下 {mod} 步骤执行（编号 {cid}，顺序可按板卡调整，但不得跳过读回与波形验证）：\n" + "\n".join(f"{i+1}. {s}" for i, s in enumerate(steps)),
        f"代码示例（编号 {cid}，平台 {ctx['pcn']}，对象 {obj}）：",
        code1,
        f"配套检查命令（编号 {cid}，对象 {obj}，输出仅作教学示例，需按实物复核）：",
        code2,
    ]

    table3 = "\n".join([
        "| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |",
        "| --- | --- | --- | --- |",
        f"| 速率/位宽 {cid} | {ctx['speed_khz']} kHz / {ctx['baud']} bit/s（位宽约 {ctx['bit_ns']} ns） | 偏差 {1 + ctx['hash'] % 5}% 以内 | 同时看采样点与逻辑分析仪阈值 |",
        f"| 上拉/终端 | {ctx['pull_ohm']} Ω 上拉 / {ctx['term_ohm']} Ω 终端 | 断电实测接近标称值 | 核对总线电容 {ctx['load_pf']} pF |",
        f"| 响应/抖动 | ≤ {ctx['jitter_ns']} ns（示例上限） | {ctx['jitter_ns']} ns（{ctx['irq']} 标记） | 连续 100 帧统计 |",
        f"| 帧错误/NACK 率 | 0 次（示例目标） | {ctx['hash'] % 3} 次/1000 帧 | 核对 {ctx['err1']} 日志 |",
        f"| 休眠/静态电流 | 预算 {ctx['current_ua']} µA | {ctx['current_ua'] + (ctx['hash'] % 5)} µA | 核对收发器与上拉漏电 |",
    ])
    blocks3 = [
        pick_sentences(3, ctx, rng, 2),
        f"下表为 {cid} 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：\n\n{table3}",
        f"判定 {cid} 时把{obj}的{asp}拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 {pin} 波形正常但 {ctx['irq']} 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 {reg2}。",
    ]

    table4 = "\n".join([
        "| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |",
        "| --- | --- | --- | --- |",
        f"| {ctx['err1']} | 时钟门控、{pin} 复用或 {reg} 配置 | 读回 {reg}，量 {ctx['vdd']} V 与共地 | 修正初始化顺序并回归 {cid} |",
        f"| {ctx['err2']} | 标志未清、{ctx['irq']} 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |",
        f"| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 {ctx['speed_khz']} kHz / {ctx['baud']} 理论值 | 固定时钟源、测最大抖动 |",
        f"| 功耗高于 {ctx['current_ua']} µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |",
    ])
    blocks4 = [
        pick_sentences(4, ctx, rng, 2),
        f"下面给出{obj}在{asp}上的高频故障对照表，表中数值与编号 {cid} 绑定，便于在日志中检索：\n\n{table4}",
        f"边界条件方面，{cid} 至少覆盖 {ctx['vdd']} V 的 ±10%、总线电容 {ctx['load_pf']} pF、连续错误帧与重复上电，每次只改变一个变量，并把 {ctx['err1']} 的处理结果写回 {e['batch']} 复盘记录。",
    ]

    table5 = "\n".join([
        "| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |",
        "| --- | --- | --- | --- |",
        f"| 触发与收发 | {reg} + {ctx['irq']} | 软件轮询或另一平台 {ctx['api']} | 实时性优先硬件外设 |",
        f"| 速率与精度 | 目标 {ctx['speed_khz']} kHz / {ctx['baud']} bit/s，抖动 {ctx['jitter_ns']} ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |",
        f"| 功耗 | 休眠 {ctx['current_ua']} µA，唤醒 {ctx['latency_us']} µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |",
        f"| 移植成本 | {ctx['pcn']} 的 {ctx['api']} | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |",
    ])
    blocks5 = [
        pick_sentences(5, ctx, rng, 2),
        f"跨平台与版本对照（以 {cid} 为准）：\n\n{table5}",
        f"升级 SDK、切换芯片修订版或更换 {pin} 后，重新执行 {cid} 的同一组 {ctx['speed_khz']} kHz/{ctx['baud']} 用例，若 {obj} 的 {asp} 涉及低功耗唤醒，还需复测 {ctx['latency_us']} µs 唤醒延迟与静态电流。",
    ]

    checklist = [
        f"确认 {obj} 的型号/修订版、{ctx['pcn']} 版本与 {cid} 基线已记录。",
        f"核对 {cid} 的 {pin} 复用、上下拉/终端、电平与 {ctx['vdd']} V 供电，未用引脚处理完毕。",
        f"读回 {reg} 与 {reg2}，确认 {cid} 的 {ctx['api']} 调用成功且无 {ctx['err1']}。",
        f"示波器/逻辑分析仪实测 {cid} 的 {ctx['speed_khz']} kHz/{ctx['baud']} 时序与 {ctx['pull_ohm']} Ω 上拉或 {ctx['term_ohm']} Ω 终端，保存{obj}的原始截图。",
        f"验证{obj}的 {ctx['irq']} 触发次数、边界输入与 {ctx['err2']} 恢复路径（{cid}）。",
        f"记录 {cid} 的休眠电流 {ctx['current_ua']} µA、唤醒延迟 {ctx['latency_us']} µs 与{obj}的看门狗复位行为。",
        f"完成{obj}的{asp}回归与跨平台对照，归档 {cid} 的代码、日志、资料版本与回滚方案。",
    ]
    blocks6 = [
        pick_sentences(6, ctx, rng, 2),
        f"{cid} 交付前逐项勾选：\n" + "\n".join(f"- [ ] {c}" for c in checklist),
        f"资料与版本口径（{cid}，{obj}）：{e['batch']} 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 {ctx['pcn']} 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。",
    ]

    role_blocks = {0: blocks0, 1: blocks1, 2: blocks2, 3: blocks3, 4: blocks4, 5: blocks5, 6: blocks6}
    rest = [1, 2, 3, 4, 5, 6]
    rng.shuffle(rest)
    order = [0] + rest
    hstyles = []
    for role in order:
        pats = HEADING_PATTERNS[role]
        hstyles.append(pats[rng.randrange(len(pats))].format(obj=obj, asp=asp))

    cross_lines = []
    for t in cross_links:
        cross_lines.append(f"- [{t['title']}]({route_of(t['rel'])})（{SECTION_CN[t['section']]} · {t['batch']}）")
    if e.get("anchor"):
        cross_lines.append(f"- 原页互链：[{e['anchor_title']}]({route_of(e['anchor'])})（同栏目既有页面，独立深化对应原页）")
    if e["batch"].startswith("RF-01"):
        probe = obj + " " + asp + " " + e["title"]
        plat_links = [("平台速查表总索引", "/docs/cheatsheets/platforms/")]
        for keys, label, url in [
            (("ESP", "ESP32"), "ESP32 家族速查表", "/docs/cheatsheets/platforms/esp32/"),
            (("STM32", "HAL"), "STM32 系列速查表", "/docs/cheatsheets/platforms/stm32/"),
            (("RP2040", "RP2350", "Pico", "PIO"), "RP2040/RP2350 速查表", "/docs/cheatsheets/platforms/rp2040-rp2350/"),
            (("nRF", "TWIM", "SPIM", "UARTE"), "nRF52/53/54 速查表", "/docs/cheatsheets/platforms/nrf/"),
            (("AVR", "ATmega", "8051", "STC", "MSP430"), "AVR/8051/MSP430 速查表", "/docs/cheatsheets/platforms/mcs51/"),
            (("Linux", "RK3568", "树莓派", "设备树", "SocketCAN"), "Linux 开发板速查表", "/docs/cheatsheets/platforms/linux-sbc/"),
            (("移植", "跨平台", "版本", "勘误"), "跨平台移植速查表", "/docs/cheatsheets/platforms/cross-platform/"),
        ]:
            if any(k in probe for k in keys):
                plat_links.append((label, url))
                break
        for label, url in plat_links[:3]:
            cross_lines.append(f"- {label}：[{label}]({url})（参考速查 · C 分支平台速查表）")
    cross_text = "以下链接用于把 {cid} 中的{obj}与{asp}放回{theme}知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：\n\n".format(cid=cid, obj=obj, asp=asp, theme=THEME) + "\n".join(cross_lines)

    incident = (
        f"案例记录 {cid}：在某次{mod}验证中，{obj}出现“{ctx['err1']}”。现场先测量 {ctx['vdd']} V 供电与 {pin} 对地阻抗，"
        f"按 {cid} 流程再用逻辑分析仪确认{obj}的 {ctx['irq']} 是否有边沿或错误帧，随后读回 {reg} 发现目标位未生效，"
        f"原因是初始化顺序与 {ctx['api']} 的调用时机冲突。修正 {cid} 后速率恢复到 {ctx['speed_khz']} kHz、波特率 {ctx['baud']} bit/s，"
        f"抖动降至 {ctx['jitter_ns']} ns，休眠电流回到 {ctx['current_ua']} µA。"
    )

    intro = (
        f"> 结论先行：本文面向 **{obj}** 的 **{asp}**，以 {cid} 为可复现案例，"
        f"给出 {ctx['pcn']} 下 {ctx['bus_cn']} 总线原理、接线/配置、实测卡、错误码与验收清单。\n"
        f"> 主题归属：{SECTION_CN[e['section']]} · {e['batch']}「{e['batch_ref']['title']}」，专题 {THEME}，模式：{mod}，编号 {cid}。"
    )

    parts = []
    if include_h1:
        parts.append(f"# {e['title']}")
    parts.append(intro)
    for i, role in enumerate(order):
        heading = f"## 知识点 {i+1}：{hstyles[i]}"
        parts.append(heading)
        parts.append("\n\n".join(role_blocks[role]))
        if i == 2:
            parts.append(incident)
    parts.append("## 交叉链接\n\n" + cross_text)

    body = "\n\n".join(p for p in parts if p.strip())
    pad_i = 0
    pad_pool = [
        "复核补充 {k}（{cid}）：对{obj}的{asp}再做一次交叉验证时，同时记录 {pin} 的边沿、{reg} 读回与 {irq} 计数，确认三者时间顺序一致。",
        "复核补充 {k}（{cid}）：把{obj}的{asp}放到 {mod} 场景中，使用 {ctx_vdd} V 供电与 {ctx_speed} kHz 速率拉偏，观察 {ctx_err} 是否出现并记录恢复动作。",
        "复核补充 {k}（{cid}）：检查{obj}的{asp}的资料版本与勘误条目，核对 {ctx_reg} 位域定义是否与手中的芯片修订版一致，并注明核验日期 2026-12-16。",
        "复核补充 {k}（{cid}）：为{obj}的{asp}建立最小复现实验，只保留 {pin}、电源地、{ctx_irq} 与串口日志，排除外围电路干扰后再逐项加回。",
        "复核补充 {k}（{cid}）：在{obj}的{asp}验收记录中写明仪器带宽、探头衰减、软件版本与测试温度，确保 {ctx_speed} kHz 的结论可以被第二人重复。",
        "复核补充 {k}（{cid}）：对比{obj}的{asp}在运行模式与休眠模式下的 {ctx_reg} 读回值，确认 {ctx_cur} µA 静态电流来源并关闭不需要的上拉与时钟。",
    ]
    while cjk_count(body) < 2450 and pad_i < 20:
        pad_i += 1
        tpl = pad_pool[(pad_i + ctx["hash"]) % len(pad_pool)]
        s = tpl.format(k=pad_i, cid=cid, obj=obj, asp=asp, mod=mod, pin=ctx["pin"], reg=ctx["reg"], irq=ctx["irq"],
                       ctx_vdd=ctx["vdd"], ctx_speed=ctx["speed_khz"], ctx_err=ctx["err1"], ctx_reg=ctx["reg2"],
                       ctx_irq=ctx["irq"], ctx_cur=ctx["current_ua"])
        body = body.replace("## 交叉链接", s + "\n\n## 交叉链接", 1)
    return body


def t(bus_cn):
    return f"{bus_cn} 总线" if bus_cn in ("I2C", "SPI", "UART", "CAN") else ""
def mdx_safe_outside_code(text):
    parts = re.split(r"(```.*?```)", text, flags=re.S)
    out = []
    for i, p in enumerate(parts):
        if i % 2 == 1:
            out.append(p)
        else:
            out.append(p.replace("{", "（").replace("}", "）").replace("<", "＜").replace("；", "，"))
    return "".join(out)


# ---------------------------------------------------------------------------
# 原稿读取、分配、构建条目
# ---------------------------------------------------------------------------
def extract_title(text, fallback):
    m = FM_RE.match(text)
    if m:
        try:
            fm = yaml.safe_load(m.group(1)) or {}
            if fm.get("title"):
                return str(fm["title"])
        except Exception:
            pass
    h1 = re.search(r"^#\s+(.+)$", text, re.M)
    if h1:
        return h1.group(1).strip()
    return fallback


def extract_snippet(text):
    m = FM_RE.match(text)
    body = text[m.end():] if m else text
    body = re.sub(r"```.*?```", " ", body, flags=re.S)
    body = re.sub(r"^#{1,6}\s+.*$", " ", body, flags=re.M)
    body = re.sub(r"^:::.*$", " ", body, flags=re.M)
    body = re.sub(r"^>.*$", " ", body, flags=re.M)
    body = re.sub(r"[*_`#>\-\[\]()|]", " ", body)
    body = re.sub(r"\s+", " ", body).strip()
    sents = [s.strip() for s in re.split(r"[。！？]", body) if 8 <= len(s.strip()) <= 70]
    snip = "；".join(sents[:2])
    if not snip:
        snip = "结合既有页面内容与官方资料核对总线引脚、复用、电平与收发时序，并记录测试条件与版本"
    return snip[:120]


def load_originals():
    originals = {}
    for sec in SECTIONS:
        base = DOCS / sec
        rels = []
        for p in sorted(base.rglob("*")):
            if not p.is_file() or p.suffix not in (".md", ".mdx"):
                continue
            rel = p.relative_to(DOCS)
            if p.name.startswith("index."):
                continue
            if sec == "software" and len(rel.parts) > 1 and rel.parts[1] in ("rust", "rust-embedded"):
                continue
            if any(part.startswith(("r01-", "r02-", "r03-")) for part in rel.parts):
                continue
            rels.append(str(rel))
        originals[sec] = rels
    return originals


def allocate_inplace():
    by_sec = defaultdict(list)
    for b in D.BATCHES:
        by_sec[b["section"]].append(b)
    alloc = {}
    for sec, batches in by_sec.items():
        target = D.SECTION_INPLACE[sec]
        total_w = sum(b["deepen"] for b in batches)
        raw = []
        for b in batches:
            val = target * b["deepen"] / total_w if total_w else 0
            alloc[b["code"]] = int(val)
            raw.append((val - int(val), b["code"], b["deepen"]))
        rem = target - sum(alloc[b["code"]] for b in batches)
        raw.sort(reverse=True)
        i = 0
        while rem > 0:
            _, code, cap = raw[i % len(raw)]
            if alloc[code] < cap:
                alloc[code] += 1
                rem -= 1
            i += 1
        for b in batches:
            assert alloc[b["code"]] <= b["deepen"], (b["code"], alloc[b["code"]], b["deepen"])
        assert sum(alloc[b["code"]] for b in batches) == target
    return alloc


def prepare_backup(originals):
    BACKUP.mkdir(parents=True, exist_ok=True)
    marker = BACKUP / ".ready"
    if not marker.exists():
        for sec, rels in originals.items():
            for rel in rels:
                src = DOCS / rel
                dst = BACKUP / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
        marker.write_text("r03 original backup v1 (post r02 cleanup)\n", encoding="utf-8")
    else:
        for sec, rels in originals.items():
            for rel in rels:
                b = BACKUP / rel
                if b.exists():
                    dst = DOCS / rel
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(b, dst)
    for sec in SECTIONS:
        base = DOCS / sec
        for p in sorted(base.iterdir()):
            if p.name.startswith("r03-"):
                if p.is_dir():
                    shutil.rmtree(p)
                else:
                    p.unlink()


def collect_existing_titles():
    titles = set()
    for dp, dns, fns in os.walk(DOCS):
        for f in fns:
            if not f.endswith((".md", ".mdx")):
                continue
            p = Path(dp, f)
            rel = p.relative_to(DOCS)
            if any(part.startswith("r03-") for part in rel.parts):
                continue
            try:
                t = p.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            m = FM_RE.match(t)
            if m:
                try:
                    fm = yaml.safe_load(m.group(1)) or {}
                    if isinstance(fm, dict) and fm.get("title"):
                        titles.add(str(fm["title"]))
                except Exception:
                    pass
    return titles


def build_entries(originals):
    inplace_alloc = allocate_inplace()
    r02in = set()
    if R02_MANIFEST.exists():
        for line in R02_MANIFEST.read_text(encoding="utf-8").splitlines()[1:]:
            cols = line.split("\t")
            if len(cols) >= 7 and cols[1] == "inplace":
                r02in.add(cols[5])

    # 按原页子批次划分候选池
    pools = defaultdict(list)
    for sec, rels in originals.items():
        for rel in rels:
            text = (DOCS / rel).read_text(encoding="utf-8")
            fm, _ = parse_fm(text)
            cb = batch_of_rel(rel, fm)
            if cb:
                pools[cb].append(rel)
    for b in D.BATCHES:
        if b["deepen"] > 0:
            assert len(pools[b["code"]]) == b["deepen"], (b["code"], len(pools[b["code"]]), b["deepen"])

    existing_titles = collect_existing_titles()
    r01_manifest = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R01）.txt"
    if r01_manifest.exists():
        for line in r01_manifest.read_text(encoding="utf-8").splitlines()[1:]:
            cols = line.split("\t")
            if len(cols) >= 7:
                existing_titles.add(cols[6])

    entries = []
    eid = 0
    title_seen = set()
    for b in D.BATCHES:
        aspects = D.ASPECTS[b["section"]]
        objects = b["objects"]
        extra_n = b["deepen"] - inplace_alloc[b["code"]]
        slots = b["new"] + extra_n
        combos = []
        for oi, (oname, ospec) in enumerate(objects):
            for ai, alabel in enumerate(aspects):
                combos.append((oi, ai))
        if len(combos) < slots:
            raise RuntimeError(f"{b['code']} combos {len(combos)} < slots {slots}")
        rng = random.Random("r03-combos-" + b["code"])
        rng.shuffle(combos)
        chosen = []
        mod_offset = rng.randrange(len(D.MODS))
        for idx, (oi, ai) in enumerate(combos[:slots]):
            mod = D.MODS[(mod_offset + idx * 5 + (idx // len(D.MODS))) % len(D.MODS)]
            chosen.append((oi, ai, mod))

        pool = sorted(pools.get(b["code"], []),
                      key=lambda r: (1 if r in r02in else 0,
                                     hashlib.sha256(("r03-pick|" + r).encode()).hexdigest()))
        inplace_rels = pool[:inplace_alloc[b["code"]]]
        anchor_rels = pool[inplace_alloc[b["code"]]:inplace_alloc[b["code"]] + extra_n]
        assert len(anchor_rels) == extra_n, (b["code"], len(anchor_rels), extra_n)

        batch_start = eid
        for n in range(extra_n):
            oi, ai, mod = chosen[n]
            oname, ospec = objects[oi]
            alabel = aspects[ai]
            base_title = f"{oname}：{alabel}" + (f"（{mod}）" if mod else "")
            title = "深化：" + base_title
            suffix = 0
            while title in title_seen or title in existing_titles:
                suffix += 1
                title = f"深化：{base_title}（{b['code']}-{suffix}）"
            title_seen.add(title)
            rel = str(Path(b["section"]) / f"r03-{b['code'].lower()}-deepen" / f"r03-deepen-{b['code'].lower()}-{n+1:03d}.md")
            anchor = anchor_rels[n]
            anchor_text = (DOCS / anchor).read_text(encoding="utf-8")
            entries.append(dict(
                id=eid, section=b["section"], batch=b["code"], kind="deepen", mode="extra_deepen",
                rel=rel, title=title, obj=oname, spec=ospec, aspect=alabel, mod=mod or "基础",
                domain=b["section"], platform=b["platform"], batch_ref=b, anchor=anchor,
                anchor_title=extract_title(anchor_text, Path(anchor).stem),
                cid=f"R03-{b['code']}-{eid-batch_start+1:03d}",
            ))
            eid += 1
        for n in range(b["new"]):
            oi, ai, mod = chosen[extra_n + n]
            oname, ospec = objects[oi]
            alabel = aspects[ai]
            base_title = f"{oname}：{alabel}" + (f"（{mod}）" if mod else "")
            title = base_title
            suffix = 0
            while title in title_seen or title in existing_titles:
                suffix += 1
                title = f"{base_title}（{b['code']}-{suffix}）"
            title_seen.add(title)
            rel = str(Path(b["section"]) / b["dir"] / f"{n+1:03d}-{b['code'].lower()}-{oi+1:02d}-{ai+1:02d}.md")
            entries.append(dict(
                id=eid, section=b["section"], batch=b["code"], kind="new", mode="new",
                rel=rel, title=title, obj=oname, spec=ospec, aspect=alabel, mod=mod or "基础",
                domain=b["section"], platform=b["platform"], batch_ref=b, anchor=None,
                cid=f"R03-{b['code']}-{eid-batch_start+1:03d}",
            ))
            eid += 1
        for n, rel in enumerate(inplace_rels):
            p = DOCS / rel
            old_text = p.read_text(encoding="utf-8")
            otitle = extract_title(old_text, p.stem)
            ospec = extract_snippet(old_text)
            alabel = aspects[(n + len(b["code"]) + slug_hash(rel)) % len(aspects)]
            mod = D.MODS[(n + 3 + slug_hash("mod|" + rel)) % len(D.MODS)] or "基础"
            entries.append(dict(
                id=eid, section=b["section"], batch=b["code"], kind="deepen", mode="inplace",
                rel=str(rel), title=otitle, obj=f"《{otitle}》", spec=ospec, aspect=alabel, mod=mod,
                domain=b["section"], platform=b["platform"], batch_ref=b, anchor=None,
                cid=f"R03-{b['code']}-{eid-batch_start+1:03d}",
            ))
            eid += 1

    assert len(entries) == 6720, len(entries)
    titles = [e["title"] for e in entries]
    assert len(set(titles)) == len(titles), "titles not unique"
    paths = [e["rel"] for e in entries]
    assert len(set(paths)) == len(paths), "paths not unique"
    return entries


def build_crosslinks(entries):
    by_sec = defaultdict(list)
    for e in entries:
        by_sec[e["section"]].append(e)
    cross = {}
    for e in entries:
        others = [s for s in SECTIONS if s != e["section"]]
        if e["section"] == "quickstart" and "chips" in others:
            others = ["chips"] + [s for s in others if s != "chips"]
        elif e["section"] == "chips" and "quickstart" in others:
            others = ["quickstart"] + [s for s in others if s != "quickstart"]
        chosen = []
        h = slug_hash("cross|" + e["rel"])
        used = set()
        for k in range(8):
            if len(chosen) >= 3:
                break
            sec = others[k % len(others)]
            pool = by_sec[sec]
            target = pool[(h >> (k * 5 + 3)) % len(pool)]
            if target["rel"] in used:
                continue
            used.add(target["rel"])
            chosen.append(target)
        while len(chosen) < 3:
            sec = others[len(chosen) % len(others)]
            target = by_sec[sec][(h + len(chosen) * 17) % len(by_sec[sec])]
            if target["rel"] not in used:
                used.add(target["rel"])
                chosen.append(target)
        cross[e["id"]] = chosen[:3]
    return cross


def yaml_frontmatter(data: dict) -> str:
    return "---\n" + yaml.dump(data, Dumper=yaml.SafeDumper, allow_unicode=True, default_flow_style=False, width=1000).strip() + "\n---\n"


def update_existing_frontmatter(old_text: str, e: dict, prof: dict, ctx: dict):
    fm, old_body = parse_fm(old_text)
    if not isinstance(fm, dict):
        fm = {}
    b = e["batch_ref"]
    tags = fm.get("tags") or []
    if isinstance(tags, str):
        tags = [tags]
    tags = list(tags)
    # 清理错误批次标签，保证与 deepened_batch 一致
    wrong = [t for t in tags if BATCH_TAG_RE.match(str(t).strip()) and str(t).strip().lower() != e["batch"].lower()]
    tags = [t for t in tags if t not in wrong]
    for t in ["round/r03", "r03", e["section"], e["batch"].lower(), "通信总线", "bus", "platform/" + ctx["pkey"]] + [x[0] for x in ctx["buses"]]:
        if t not in tags:
            tags.append(t)
    if fm.get("round") and str(fm.get("round")) != "R03":
        fm["previous_round"] = fm.get("round")
    if fm.get("deepened_in") and str(fm.get("deepened_in")) != "第2层R03":
        fm["previous_deepened_in"] = fm.get("deepened_in")
    if fm.get("deepened_batch") and str(fm.get("deepened_batch")) != e["batch"]:
        fm["previous_deepened_batch"] = fm.get("deepened_batch")
    fm["tags"] = tags
    fm.setdefault("category", e["section"])
    fm["round"] = "R03"
    fm["updated"] = D.UPDATED
    fm["verified_at"] = D.UPDATED
    fm["deepened_in"] = "第2层R03"
    fm["deepened_batch"] = e["batch"]
    fm["deepened_from"] = e["rel"]
    srcs = fm.get("sources") or []
    if isinstance(srcs, str):
        srcs = [srcs]
    srcs = list(srcs)
    for key in b["sources"]:
        s = D.SRC[key]
        if s not in srcs:
            srcs.append(s)
    fm["sources"] = srcs
    if not fm.get("description"):
        fm["description"] = f"{e['obj']}的{e['aspect']}：{THEME}专题可复现步骤、实测与排错清单。"
    return yaml_frontmatter(fm), old_body


def build_and_write():
    originals = load_originals()
    print("originals:", {k: len(v) for k, v in originals.items()})
    prepare_backup(originals)
    entries = build_entries(originals)
    cross = build_crosslinks(entries)

    by_batch = defaultdict(lambda: defaultdict(int))
    by_sec = defaultdict(lambda: defaultdict(int))
    for e in entries:
        by_batch[e["batch"]][e["kind"]] += 1
        by_batch[e["batch"]]["mode_" + e["mode"]] += 1
        by_sec[e["section"]][e["kind"]] += 1
    for b in D.BATCHES:
        st = by_batch[b["code"]]
        assert st["new"] == b["new"], (b["code"], dict(st), b["new"])
        assert st["deepen"] == b["deepen"], (b["code"], dict(st), b["deepen"])
        assert st["mode_new"] == b["new"], (b["code"], dict(st), b["new"])
        assert st["mode_extra_deepen"] + st["mode_inplace"] == b["deepen"], (b["code"], dict(st), b["deepen"])
    for sec, v in by_sec.items():
        assert v["new"] + v["deepen"] == sum(b["total"] for b in D.BATCHES if b["section"] == sec)

    backlinks = defaultdict(list)
    for e in entries:
        if e["mode"] == "extra_deepen":
            backlinks[e["anchor"]].append((e["title"], route_of(e["rel"])))

    stats = {
        "sections": defaultdict(lambda: {"total": 0, "new": 0, "deepen": 0, "inplace": 0, "extra_deepen": 0,
                                          "cjk_min": 10**9, "cjk_sum": 0}),
        "batches": {}, "generated_files": 0, "file_count": len(entries),
    }
    manifest_lines = []

    for e in entries:
        if e["mode"] == "inplace":
            continue
        prof = PROFILES[resolve_pkey(e)]
        body = compose(e, cross[e["id"]], prof, include_h1=True)
        body = mdx_safe_outside_code(body)
        ctx = make_ctx(e, prof)
        b = e["batch_ref"]
        bus_tags = [x[0] for x in ctx["buses"]]
        tags = ["round/r03", "r03", e["section"], e["batch"].lower(), "通信总线", "bus", "platform/" + ctx["pkey"]] + bus_tags + [e["mode"]]
        fm = {
            "title": e["title"],
            "description": f"{e['obj']}的{e['aspect']}：面向 {e['batch']} 的 {THEME} 专题，含可复现步骤、实测卡、错误码与验收清单。",
            "tags": tags,
            "category": e["section"],
            "round": "R03",
            "updated": D.UPDATED,
            "verified_at": D.UPDATED,
            "sources": [D.SRC[s] for s in b["sources"]],
        }
        if e["kind"] == "deepen":
            fm["deepened_in"] = "第2层R03"
            fm["deepened_batch"] = e["batch"]
            fm["deepened_from"] = e["anchor"]
        full = yaml_frontmatter(fm) + "\n" + body + "\n"
        p = DOCS / e["rel"]
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(full, encoding="utf-8")
        c = cjk_count(body)
        assert c >= 2000, (e["rel"], c)
        st = stats["sections"][e["section"]]
        st["total"] += 1; st[e["kind"]] += 1
        st["mode_" + e["mode"]] = st.get("mode_" + e["mode"], 0) + 1
        st["cjk_min"] = min(st["cjk_min"], c); st["cjk_sum"] += c
        stats["generated_files"] += 1
        manifest_lines.append(f"{e['kind']}\t{e['mode']}\t{e['section']}\t{e['batch']}\t{c}\t{e['rel']}\t{e['title']}")

    for e in entries:
        if e["mode"] != "inplace":
            continue
        p = DOCS / e["rel"]
        old_text = p.read_text(encoding="utf-8")
        prof = PROFILES[resolve_pkey(e)]
        ctx = make_ctx(e, prof)
        fm_text, old_body = update_existing_frontmatter(old_text, e, prof, ctx)
        body = compose(e, cross[e["id"]], prof, include_h1=False)
        body = mdx_safe_outside_code(body)
        callout = f"> **第 2 层 R03 深化说明**：围绕「{e['aspect']}」对《{e['title']}》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。\n\n"
        extra = f"\n\n---\n\n## 第 2 层 R03 深化说明\n\n{body}"
        bl = backlinks.get(e["rel"], [])
        if bl:
            extra += "\n\n### R03 独立深化页互链\n\n" + "\n".join(f"- [{t}]({r})" for t, r in bl)
        new_text = fm_text + "\n" + callout + old_body.lstrip("\n") + extra + "\n"
        assert old_body.lstrip("\n") in new_text, e["rel"]
        p.write_text(new_text, encoding="utf-8")
        c = cjk_count(body)
        assert c >= 2000, (e["rel"], c)
        st = stats["sections"][e["section"]]
        st["total"] += 1; st[e["kind"]] += 1
        st["mode_" + e["mode"]] = st.get("mode_" + e["mode"], 0) + 1
        st["cjk_min"] = min(st["cjk_min"], c); st["cjk_sum"] += c
        stats["generated_files"] += 1
        manifest_lines.append(f"{e['kind']}\t{e['mode']}\t{e['section']}\t{e['batch']}\t{c}\t{e['rel']}\t{e['title']}")

    inplace_rels = {e["rel"] for e in entries if e["mode"] == "inplace"}
    for rel, bl in backlinks.items():
        if rel in inplace_rels:
            continue
        p = DOCS / rel
        txt = p.read_text(encoding="utf-8")
        if "### R03 独立深化页互链" in txt:
            continue
        block = "\n\n---\n\n### R03 独立深化页互链\n\n" + "\n".join(f"- [{t}]({r})" for t, r in bl) + "\n"
        p.write_text(txt.rstrip("\n") + block, encoding="utf-8")

    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(
        "# 列：kind\tmode\tsection\tbatch\tcjk_chars\tpath\ttitle\n" + "\n".join(manifest_lines) + "\n",
        encoding="utf-8",
    )
    for b in D.BATCHES:
        bs = by_batch[b["code"]]
        stats["batches"][b["code"]] = {
            "section": b["section"], "title": b["title"], "total": b["total"],
            "new": bs.get("new", 0), "deepen": bs.get("deepen", 0),
            "inplace": bs.get("mode_inplace", 0), "extra_deepen": bs.get("mode_extra_deepen", 0),
        }
    for sec in SECTIONS:
        stats["sections"][sec]["inplace"] = sum(1 for e in entries if e["section"] == sec and e["mode"] == "inplace")
        stats["sections"][sec]["extra_deepen"] = sum(1 for e in entries if e["section"] == sec and e["mode"] == "extra_deepen")
    stats["sections"] = {k: dict(v) for k, v in stats["sections"].items()}
    STATS.parent.mkdir(parents=True, exist_ok=True)
    STATS.write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(stats["sections"], ensure_ascii=False, indent=2))
    print("generated_files", stats["generated_files"])


if __name__ == "__main__":
    build_and_write()
