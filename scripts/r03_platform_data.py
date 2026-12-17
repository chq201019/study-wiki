# -*- coding: utf-8 -*-
"""第2层 R03 多平台硬件速查表 · 通信总线（I2C/SPI/UART/CAN）元数据。

复用 R02 的系列/板卡基础元数据（型号、SDK、文档版本、来源、引脚与命令），
为每个细分型号补充总线实例、引脚、寄存器、API、错误码与命令口径。
所有数据按系列分别维护；跨系列事实只出现在 *_cross / cross-platform 页。
核验日期：2026-12-16。
"""
import re
import r02_platform_data as R2

SUB = R2.SUB


def B(inst, pins, regs, apis, errs, note, cmds=None):
    return {
        "inst": inst,
        "pins": pins,
        "regs": regs,
        "apis": apis,
        "errs": errs,
        "note": note,
        "cmds": cmds or [],
    }


def _extract_pins(key, pattern, extras=None, limit=7):
    out = []
    for e in extras or []:
        if e not in out:
            out.append(e)
    m = SUB[key]
    for p in list(m.get("pins", [])) + list(m.get("modules", [])):
        if re.search(pattern, p) and p not in out:
            out.append(p)
    for fb in (extras or []):
        if fb not in out:
            out.append(fb)
    return out[:limit]


def _add_cmds(key, *extra):
    out = []
    for x in list(SUB[key].get("commands", [])) + [e for e in extra if e]:
        if x not in out:
            out.append(x)
    return out[:8]


# ===================================================================== ESP32 家族
ESP_REGS = {
    "i2c": ["I2C_SCL_LOW_PERIOD_REG", "I2C_SDA_HIGH_PERIOD_REG", "I2C_CTR_REG", "I2C_STATUS_REG", "I2C_CMD0_REG", "I2C_FIFO_CONF_REG"],
    "spi": ["SPI_CMD_REG", "SPI_CLKDIV_REG", "SPI_USER_REG", "SPI_W0_REG", "SPI_MOSI_DLEN_REG", "SPI_MISO_DLEN_REG"],
    "uart": ["UART_CONF0_REG", "UART_CONF1_REG", "UART_CLKDIV_REG", "UART_STATUS_REG", "UART_FIFO_REG", "UART_INT_RAW_REG"],
    "can": ["TWAI_MODE_REG", "TWAI_BUS_TIMING_0_REG", "TWAI_BUS_TIMING_1_REG", "TWAI_STATUS_REG", "TWAI_INT_RAW_REG", "TWAI_ACCEPTANCE_FILTER_REG"],
}
MCP_REGS = ["CANCTRL", "CNF1", "CNF2", "CNF3", "TXB0CTRL", "RXB0CTRL", "CANINTF"]
ESP_APIS = {
    "i2c": ["i2c_new_master_bus()", "i2c_master_bus_add_device()", "i2c_master_transmit()", "i2c_master_receive()", "i2c_master_probe()", "i2c_master_bus_reset()"],
    "spi": ["spi_bus_initialize()", "spi_bus_add_device()", "spi_device_polling_transmit()", "spi_device_queue_trans()", "spi_device_get_trans_result()", "spi_bus_remove_device()"],
    "uart": ["uart_param_config()", "uart_set_pin()", "uart_driver_install()", "uart_write_bytes()", "uart_read_bytes()", "uart_flush_input()"],
    "can": ["twai_driver_install()", "twai_start()", "twai_transmit()", "twai_receive()", "twai_read_alerts()", "twai_initiate_recovery()"],
}
ESP_ERRS = {
    "i2c": ["ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）", "ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）", "ESP_FAIL（从机 NACK 设备地址或寄存器）", "ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）", "E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低"],
    "spi": ["ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）", "ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误）", "ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）", "E (xxx) spi: spi_bus_initialize: no free SPI host", "SPI_TRANS_FAIL_NO_START（总线未正确初始化）"],
    "uart": ["ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）", "ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）", "UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出）", "UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）", "E (xxx) uart: uart_driver_install: ... already installed"],
    "can": ["ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）", "ESP_ERR_INVALID_STATE（TWAI 未 install/start）", "TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）", "TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）", "TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）"],
}


def _esp32_bus(key, i2c_pins, spi_pins, uart_pins, can_pins, can_kind="twai", can_inst=None, can_note=""):
    pins_i2c = _extract_pins(key, r"I2C|SDA|SCL", i2c_pins, limit=7)
    pins_spi = _extract_pins(key, r"SPI|SCK|MOSI|MISO|CS", spi_pins, limit=7)
    pins_uart = _extract_pins(key, r"UART|TX|RX|串口", uart_pins, limit=7)
    pins_can = _extract_pins(key, r"CAN|TWAI|收发器", can_pins, limit=7)
    if can_kind == "twai":
        can_regs = ESP_REGS["can"]
        can_errs = ESP_ERRS["can"]
        inst_can = can_inst or "TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）"
        apis_can = ESP_APIS["can"]
    else:
        can_regs = MCP_REGS
        can_errs = ["MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）", "CANINTF.TX0IF/RX0IF 未清导致中断重复", "EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动", "SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败", "INT 引脚未接或未配置下降沿中断导致丢失报文"]
        inst_can = can_inst or "无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器"
        apis_can = ["spi_bus_initialize()", "spi_device_polling_transmit()", "mcp2515_reset()", "mcp2515_set_bitrate()", "mcp2515_send_message()", "mcp2515_read_message()"]
    cmds_i2c = _add_cmds(key, "idf.py menuconfig  # Component config -> ESP-Driver:I2C", "idf.py -p /dev/ttyACM0 monitor")
    cmds_spi = _add_cmds(key, "idf.py menuconfig  # Component config -> ESP-Driver:SPI", "idf.py -p /dev/ttyACM0 monitor")
    cmds_uart = _add_cmds(key, "idf.py menuconfig  # Component config -> ESP-Driver:UART", "idf.py -p /dev/ttyACM0 monitor")
    cmds_can = _add_cmds(key, "idf.py menuconfig  # Component config -> ESP-Driver:TWAI", "idf.py -p /dev/ttyACM0 monitor")
    return {
        "i2c": B("I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）", pins_i2c, ESP_REGS["i2c"], ESP_APIS["i2c"], ESP_ERRS["i2c"],
                 "开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device；先 i2c_master_probe() 扫地址再传数据。", cmds_i2c),
        "spi": B("SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）", pins_spi, ESP_REGS["spi"], ESP_APIS["spi"], ESP_ERRS["spi"],
                 "SPI 主机需配置 host/时钟/CPOL/CPHA/CS；DMA 模式下缓冲需 DMA 可用内存；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚。", cmds_spi),
        "uart": B("UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）", pins_uart, ESP_REGS["uart"], ESP_APIS["uart"], ESP_ERRS["uart"],
                  "UART0 默认用于下载与日志，外设通信优先 UART1/UART2；TX/RX 必须交叉并共地；RS485 需外接收发器与方向控制引脚；DMA 可用时开启 UART DMA + IDLE 断帧。", cmds_uart),
        "can": B(inst_can, pins_can, can_regs, apis_can, can_errs,
                 can_note or "CAN 必须经 3.3V CAN 收发器（如 SN65HVD230/TJA1050 电平确认）接差分总线，两端各 120Ω 终端；TWAI 位定时与采样点按总线长度/波特率计算，错误计数超限会进入 BUS_OFF。", cmds_can),
    }


BUS = {}
BUS["esp32-classic"] = _esp32_bus(
    "esp32-classic",
    ["GPIO21 SDA / GPIO22 SCL（I2C1 常用）", "GPIO25/GPIO26 可重映射任意 GPIO"],
    ["GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）", "GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2）"],
    ["GPIO1 TX / GPIO3 RX（UART0）", "GPIO17 TX / GPIO16 RX（UART2）"],
    ["GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）"],
    can_note="TWAI 需外接 CAN 收发器；GPIO4/GPIO5 仅为常用示例，可按 GPIO 矩阵重映射，但不得占用 GPIO6–11（SPI Flash）。",
)
BUS["esp32-s2"] = _esp32_bus(
    "esp32-s2",
    ["GPIO8 SDA / GPIO9 SCL（I2C 常用）", "GPIO33/GPIO34 可按 GPIO 矩阵重映射"],
    ["GPIO11 SCK / GPIO12 MOSI / GPIO13 MISO / GPIO10 CS（SPI2/FSPI）"],
    ["GPIO43 TX / GPIO44 RX（UART0）", "GPIO17 TX / GPIO18 RX（UART1）"],
    ["GPIO4 TX / GPIO5 RX（外接 CAN 收发器）"],
    can_kind="ext",
    can_inst="CAN（按型号/ESP-IDF target 支持表核对；常用外置 MCP2515/SPI + CAN 收发器）",
    can_note="S2 的 CAN 方案需按 ESP-IDF v5.5.x 目标支持表核对内置控制器，若无则用 SPI2 外接 MCP2515 与 3.3V CAN 收发器；两端 120Ω 终端不可省。",
)
BUS["esp32-s3"] = _esp32_bus(
    "esp32-s3",
    ["GPIO8 SDA / GPIO9 SCL（I2C 常用）", "GPIO4/GPIO5 可作备用 I2C"],
    ["GPIO12 SCK / GPIO11 MOSI / GPIO13 MISO / GPIO10 CS（SPI2）", "GPIO14–GPIO17 可作 QSPI/SPI3 备用"],
    ["GPIO43 TX / GPIO44 RX（UART0）", "GPIO17 TX / GPIO18 RX（UART1）"],
    ["GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）"],
    can_note="TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37。",
)
BUS["esp32-c3"] = _esp32_bus(
    "esp32-c3",
    ["GPIO8 SDA / GPIO9 SCL（I2C 常用，注意 GPIO9 为 BOOT）", "GPIO4/GPIO5 可作备用 I2C"],
    ["GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）"],
    ["GPIO20 RX / GPIO21 TX（UART0）", "GPIO4 TX / GPIO5 RX（UART1 备用）"],
    ["GPIO3 TX / GPIO4 RX（外接 CAN 收发器）"],
    can_kind="ext",
    can_inst="CAN（按型号/ESP-IDF target 支持表核对；常用外置 MCP2515/SPI + CAN 收发器）",
    can_note="C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515；GPIO8/9 同时是 strapping/BOOT，外接 I2C 上拉不得拉偏启动电平。",
)
BUS["esp32-c6"] = _esp32_bus(
    "esp32-c6",
    ["GPIO6 SDA / GPIO7 SCL（I2C 常用）", "GPIO22/GPIO23 可按 IO_MUX 重映射"],
    ["GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）"],
    ["GPIO16 TX / GPIO17 RX（UART0，按板级原理图）", "GPIO8 TX / GPIO9 RX（UART1 可选）"],
    ["GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）"],
    can_note="TWAI 需外接 CAN 收发器；GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚。",
)
BUS["esp32-others"] = _esp32_bus(
    "esp32-others",
    ["I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4）", "GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件"],
    ["SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）", "SPI Flash/PSRAM 占用引脚禁止外接"],
    ["UART0 默认下载/日志 TX/RX（按型号 DS）", "UART1/其他实例按型号 target 支持表"],
    ["CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器"],
    can_kind="ext",
    can_note="C2/C5/C61/H2/P4 的 CAN 能力差异大：先查 ESP-IDF v5.5.x target 支持表与对应 TRM，再选内置控制器或 SPI 外接 MCP2515；所有型号都需要 3.3V CAN 收发器与 120Ω 终端。",
)

# ===================================================================== STM32 各系列
STM32_REGS = {
    "i2c_v1": ["I2C_CR1", "I2C_CR2", "I2C_SR1", "I2C_SR2", "I2C_DR", "I2C_CCR", "I2C_TRISE"],
    "i2c_v2": ["I2C_CR1", "I2C_CR2", "I2C_TIMINGR", "I2C_ISR", "I2C_ICR", "I2C_RXDR", "I2C_TXDR"],
    "spi_std": ["SPI_CR1", "SPI_CR2", "SPI_SR", "SPI_DR"],
    "spi_h7": ["SPI_CR1", "SPI_CR2", "SPI_CFG1", "SPI_CFG2", "SPI_SR", "SPI_TXDR", "SPI_RXDR"],
    "uart_v1": ["USART_SR", "USART_DR", "USART_BRR", "USART_CR1", "USART_CR2", "USART_CR3"],
    "uart_v2": ["USART_CR1", "USART_CR2", "USART_CR3", "USART_BRR", "USART_ISR", "USART_RDR", "USART_TDR"],
    "can_bx": ["CAN_MCR", "CAN_MSR", "CAN_TSR", "CAN_RF0R", "CAN_RF1R", "CAN_IER", "CAN_BTR"],
    "can_fd": ["FDCAN_CCCR", "FDCAN_NBTP", "FDCAN_DBTP", "FDCAN_RXF0S", "FDCAN_TXFQS", "FDCAN_IR", "FDCAN_TXBC"],
    "can_mcp": MCP_REGS,
}
STM32_APIS = {
    "i2c": ["HAL_I2C_Master_Transmit()", "HAL_I2C_Master_Receive()", "HAL_I2C_Mem_Read()", "HAL_I2C_IsDeviceReady()", "HAL_I2C_Slave_Seq_Receive_IT()", "LL_I2C_TransmitData8()"],
    "spi": ["HAL_SPI_Transmit()", "HAL_SPI_Receive()", "HAL_SPI_TransmitReceive()", "HAL_SPI_Transmit_DMA()", "HAL_SPI_ErrorCallback()", "LL_SPI_TransmitData8()"],
    "uart": ["HAL_UART_Transmit()", "HAL_UART_Receive_IT()", "HAL_UARTEx_ReceiveToIdle_DMA()", "HAL_UART_ErrorCallback()", "HAL_UART_Transmit_DMA()", "LL_USART_TransmitData8()"],
    "can": ["HAL_CAN_Start()", "HAL_CAN_AddTxMessage()", "HAL_CAN_GetRxMessage()", "HAL_CAN_ActivateNotification()", "HAL_FDCAN_Start()", "HAL_FDCAN_AddMessageToTxFifoQ()", "HAL_FDCAN_GetRxMessage()", "HAL_FDCAN_ConfigFilter()"],
}
STM32_ERR_BASE = {
    "i2c": ["HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）", "HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）", "HAL_I2C_ERROR_ARLO（多主仲裁丢失）", "HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）", "HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）"],
    "spi": ["HAL_SPI_ERROR_OVR（接收溢出未及时读）", "HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）", "HAL_SPI_ERROR_CRC（CRC 校验失败）", "HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）", "HAL_TIMEOUT（DMA/轮询超时）"],
    "uart": ["HAL_UART_ERROR_ORE（接收溢出）", "HAL_UART_ERROR_FE（帧错误，波特率/地线异常）", "HAL_UART_ERROR_NE（噪声错误）", "HAL_UART_ERROR_PE（校验错误）", "HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发"],
    "can": ["HAL_CAN_ERROR_BOF（Bus-Off）", "HAL_CAN_ERROR_EPV（错误被动）", "HAL_CAN_ERROR_EWG（错误警告）", "HAL_CAN_ERROR_ACK（无节点 ACK）", "HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）", "HAL_TIMEOUT（发送邮箱/FIFO 无空闲）"],
}

STM32_PARAMS = {
    "stm32-f0": dict(i2c="v2", spi="std", uart="v2", can="bx", i2c_inst="I2C1/I2C2（F0x0/x1/x3 最多 2 路；F030 单路）", spi_inst="SPI1/SPI2", uart_inst="USART1/USART2（部分型号含 USART3/4）", can_inst="bxCAN（F072 等型号；其余型号无内置 CAN）", can_pins="PA11 CAN_RX / PA12 CAN_TX（F072 等型号，按 AF 表）"),
    "stm32-f1": dict(i2c="v1", spi="std", uart="v1", can="bx", i2c_inst="I2C1/I2C2", spi_inst="SPI1/SPI2/SPI3（按封装）", uart_inst="USART1/USART2/USART3（按封装；部分含 UART4/5）", can_inst="bxCAN（CAN1，F103 等型号）", can_pins="PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）"),
    "stm32-f2": dict(i2c="v1", spi="std", uart="v1", can="bx", i2c_inst="I2C1/I2C2/I2C3", spi_inst="SPI1/SPI2/SPI3", uart_inst="USART1–USART3/UART4/5（按型号）", can_inst="bxCAN（CAN1/CAN2）", can_pins="PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）"),
    "stm32-f3": dict(i2c="v2", spi="std", uart="v2", can="bx", i2c_inst="I2C1/I2C2/I2C3（按型号）", spi_inst="SPI1/SPI2/SPI3", uart_inst="USART1–USART3（部分型号含 UART4/5）", can_inst="bxCAN（部分 F3 型号带 CAN，按 DS 确认）", can_pins="PA11 CAN_RX / PA12 CAN_TX（按 AF 表）"),
    "stm32-f4": dict(i2c="v1", spi="std", uart="v1", can="bx", i2c_inst="I2C1/I2C2/I2C3", spi_inst="SPI1–SPI6（按型号/封装）", uart_inst="USART1/USART2/USART3/USART6/UART4/5（按型号）", can_inst="bxCAN（CAN1/CAN2，按型号）", can_pins="PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）"),
    "stm32-f7": dict(i2c="v2", spi="std", uart="v2", can="bx", i2c_inst="I2C1–I2C4（按型号）", spi_inst="SPI1–SPI6（按型号/封装）", uart_inst="USART1/USART2/USART3/USART6/UART4/5/7/8（按型号）", can_inst="bxCAN（CAN1/CAN2/CAN3，按型号）", can_pins="PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）"),
    "stm32-g0": dict(i2c="v2", spi="std", uart="v2", can="fd", i2c_inst="I2C1/I2C2（按型号）", spi_inst="SPI1/SPI2（部分型号含 SPI3）", uart_inst="USART1/USART2（部分含 USART3/4 与 LPUART1）", can_inst="FDCAN（G0B/G0C 等型号；无 CAN 型号按 DS 确认）", can_pins="PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）"),
    "stm32-g4": dict(i2c="v2", spi="std", uart="v2", can="fd", i2c_inst="I2C1–I2C4（按型号）", spi_inst="SPI1–SPI4（按型号）", uart_inst="USART1–USART3/UART4/5/LPUART1（按型号）", can_inst="FDCAN（FDCAN1，按型号）", can_pins="PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）"),
    "stm32-h5": dict(i2c="v2", spi="h7", uart="v2", can="fd", i2c_inst="I2C1–I2C4（按型号）", spi_inst="SPI1–SPI6（按型号）", uart_inst="USART1–USART3/UART4/UART5/LPUART1（按型号）", can_inst="FDCAN（FDCAN1，按型号）", can_pins="PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）"),
    "stm32-h7": dict(i2c="v2", spi="h7", uart="v2", can="fd", i2c_inst="I2C1–I2C4（按型号）", spi_inst="SPI1–SPI6（按型号）", uart_inst="USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）", can_inst="FDCAN（FDCAN1/FDCAN2，按型号）", can_pins="PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）"),
    "stm32-l0": dict(i2c="v2", spi="std", uart="v2", can="none", i2c_inst="I2C1/I2C2（按型号）", spi_inst="SPI1/SPI2", uart_inst="USART1/USART2/LPUART1（按型号）", can_inst="无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）", can_pins="无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断"),
    "stm32-l1": dict(i2c="v1", spi="std", uart="v1", can="none", i2c_inst="I2C1/I2C2", spi_inst="SPI1/SPI2/SPI3", uart_inst="USART1–USART3（部分含 UART4/5）", can_inst="无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）", can_pins="无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO"),
    "stm32-l4": dict(i2c="v2", spi="std", uart="v2", can="bx", i2c_inst="I2C1–I2C4（按型号）", spi_inst="SPI1–SPI3", uart_inst="USART1–USART3/UART4/5/LPUART1（按型号）", can_inst="bxCAN（CAN1，部分 L4 型号带 CAN）", can_pins="PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）"),
    "stm32-l5": dict(i2c="v2", spi="std", uart="v2", can="fd", i2c_inst="I2C1–I2C4（按型号）", spi_inst="SPI1–SPI3", uart_inst="USART1–USART3/UART4/5/LPUART1（按型号）", can_inst="FDCAN（FDCAN1，按型号）", can_pins="PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）"),
    "stm32-u0-u5": dict(i2c="v2", spi="std", uart="v2", can="fd", i2c_inst="I2C1–I2C4（U5；U0 按 1–2 路）", spi_inst="SPI1–SPI3（按型号）", uart_inst="USART1–USART3/UART4/LPUART1（按型号）", can_inst="FDCAN（U5；U0 按 DS 确认）", can_pins="PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS）"),
    "stm32-wb-wl": dict(i2c="v2", spi="std", uart="v2", can="none", i2c_inst="I2C1/I2C3（按型号）", spi_inst="SPI1/SPI2", uart_inst="USART1/USART2/LPUART1（按型号）", can_inst="无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）", can_pins="无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO"),
    "stm32-mp1": dict(i2c="v2", spi="std", uart="v2", can="fd", i2c_inst="I2C1–I2C6（M4 侧与 Linux 侧按核/DT 分配）", spi_inst="SPI1–SPI6（按型号与核）", uart_inst="USART1–USART3/UART4/5/7/8（按型号与核）", can_inst="FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）", can_pins="CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器）"),
}
STM32_PIN_EXTRAS = {
    "stm32-f0": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PB10 SCL / PB11 SDA（I2C2）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-f1": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PB10 SCL / PB11 SDA（I2C2）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）", "PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-f2": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PB10 SCL / PB11 SDA（I2C2）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-f3": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PA9 SCL / PA10 SDA（I2C2 按 AF 表）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-f4": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PB10 SCL / PB11 SDA（I2C2）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）", "PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-f7": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PB10 SCL / PB11 SDA（I2C2）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-g0": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PA9 SCL / PA10 SDA（I2C2 按 AF 表）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-g4": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PA9 SCL / PA10 SDA（I2C2 按 AF 表）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-h5": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PB10 SCL / PB11 SDA（I2C2）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-h7": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PB10 SCL / PB11 SDA（I2C2）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-l0": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PB10 SCL / PB11 SDA（I2C2）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-l1": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PB10 SCL / PB11 SDA（I2C2）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-l4": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PB10 SCL / PB11 SDA（I2C2）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-l5": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PB10 SCL / PB11 SDA（I2C2）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-u0-u5": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PB10 SCL / PB11 SDA（I2C2）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-wb-wl": {"i2c": ["PB6 SCL / PB7 SDA（I2C1）", "PA9 SCL / PA10 SDA（I2C3 按 AF 表）"], "spi": ["PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）"], "uart": ["PA9 TX / PA10 RX（USART1）", "PA2 TX / PA3 RX（USART2）"]},
    "stm32-mp1": {"i2c": ["I2C1 SCL/SDA 按板级 pinctrl（M4/Linux 协商）", "I2C2/I2C4 按载板排针与 DT"], "spi": ["SPI1 SCK/MISO/MOSI 按板级 pinctrl"], "uart": ["UART4 TX/RX（ST-LINK VCP 调试串口）", "USART2 按载板排针"]},
}


def _stm32_bus(key):
    p = STM32_PARAMS[key]
    m = SUB[key]
    ex = STM32_PIN_EXTRAS.get(key, {})
    can_pins = [p["can_pins"]] if p["can"] != "none" else [p["can_pins"]]
    pins_i2c = _extract_pins(key, r"I2C|SDA|SCL", ex.get("i2c", []), limit=7)
    pins_spi = _extract_pins(key, r"SPI|SCK|MOSI|MISO|CS", ex.get("spi", []), limit=7)
    pins_uart = _extract_pins(key, r"US(?:ART)?|LPUART|UART|TX|RX", ex.get("uart", []), limit=7)
    pins_can = can_pins + _extract_pins(key, r"CAN|收发器", [], limit=4)
    can_regs = STM32_REGS[{"none": "can_mcp", "bx": "can_bx", "fd": "can_fd"}[p["can"]]]
    if p["can"] == "bx":
        can_apis = ["HAL_CAN_Start()", "HAL_CAN_Stop()", "HAL_CAN_AddTxMessage()", "HAL_CAN_GetRxMessage()", "HAL_CAN_ActivateNotification()", "HAL_CAN_ConfigFilter()", "LL_CAN_Transmit()"]
        can_errs = ["HAL_CAN_ERROR_BOF（Bus-Off）", "HAL_CAN_ERROR_EPV（错误被动）", "HAL_CAN_ERROR_EWG（错误警告）", "HAL_CAN_ERROR_ACK（无节点 ACK）", "HAL_TIMEOUT（发送邮箱无空闲或总线忙）"]
    elif p["can"] == "fd":
        can_apis = ["HAL_FDCAN_Start()", "HAL_FDCAN_Stop()", "HAL_FDCAN_AddMessageToTxFifoQ()", "HAL_FDCAN_GetRxMessage()", "HAL_FDCAN_ConfigFilter()", "HAL_FDCAN_ActivateNotification()", "HAL_FDCAN_ConfigGlobalFilter()"]
        can_errs = ["HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）", "HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复", "FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除", "HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）", "HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）"]
    else:
        can_apis = ["HAL_SPI_Transmit()", "HAL_SPI_TransmitReceive()", "HAL_SPI_Transmit_DMA()", "mcp2515_reset()（外置驱动）", "mcp2515_set_bitrate()（外置驱动）", "mcp2515_send_message()（外置驱动）"]
        can_errs = ["外置 MCP2515 SPI 读回 0xFF/0x00（SPI 时钟、CS、供电或 8 MHz 晶振）", "MCP2515 CANINTF.TX0IF/RX0IF 未清导致中断重复", "EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失）", "SPI 片选/CPOL/CPHA 不匹配导致寄存器配置失败", "MCP2515 中断引脚未接或未配置 GPIO EXTI"]
    can_note = ("CAN 必须经 3.3V CAN 收发器接入差分总线，两端各 120Ω 终端；FDCAN 需配置位定时/采样点（NBTP/DBTP）与过滤器（Rx FIFO）"
                if p["can"] != "none" else
                "本系列无内置 CAN：用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接 GPIO EXTI；仍需 120Ω 终端与共地。")
    if p["can"] == "bx":
        can_note = "bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）；必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。"
    if p["can"] == "fd":
        can_note = "FDCAN 需配置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器；经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚。"
    return {
        "i2c": B(p["i2c_inst"], pins_i2c, STM32_REGS["i2c_" + p["i2c"]], STM32_APIS["i2c"], list(STM32_ERR_BASE["i2c"]),
                 "I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）；先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE；发送地址左移 1 位（7-bit）。",
                 _add_cmds(key, "STM32CubeMX -q project.ioc", "STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst")),
        "spi": B(p["spi_inst"], pins_spi, STM32_REGS["spi_" + p["spi"]], STM32_APIS["spi"], list(STM32_ERR_BASE["spi"]),
                 "SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF；长线/高频加串联电阻并查信号完整性。",
                 _add_cmds(key, "STM32CubeMX -q project.ioc", "arm-none-eabi-gdb build/firmware.elf")),
        "uart": B(p["uart_inst"], pins_uart, STM32_REGS["uart_" + p["uart"]], STM32_APIS["uart"], list(STM32_ERR_BASE["uart"]),
                  "USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误；TX/RX 交叉并共地；RS485 需外接收发器与 DE/RE 方向控制引脚；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE。",
                  _add_cmds(key, "STM32CubeMX -q project.ioc", "STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst")),
        "can": B(p["can_inst"], pins_can, can_regs, can_apis, can_errs, can_note,
                 _add_cmds(key, "STM32CubeMX -q project.ioc", "STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst")),
    }


for _k in STM32_PARAMS:
    BUS[_k] = _stm32_bus(_k)

# ===================================================================== RP2040 / RP2350
RP_PINS = {
    "rp2040": {
        "i2c": ["GPIO4 SDA / GPIO5 SCL（I2C0）", "GPIO2 SDA / GPIO3 SCL（I2C1）"],
        "spi": ["GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例）", "GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1）"],
        "uart": ["GPIO0 TX / GPIO1 RX（UART0）", "GPIO4 TX / GPIO5 RX（UART1）"],
        "can": ["GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT"],
    },
    "rp2350": {
        "i2c": ["GPIO4 SDA / GPIO5 SCL（I2C0）", "GPIO2 SDA / GPIO3 SCL（I2C1）"],
        "spi": ["GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例）", "GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1）"],
        "uart": ["GPIO0 TX / GPIO1 RX（UART0）", "GPIO4 TX / GPIO5 RX（UART1）"],
        "can": ["GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT"],
    },
}


def _rp_bus(key):
    p = RP_PINS[key]
    return {
        "i2c": B("I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）", _extract_pins(key, r"I2C|SDA|SCL", p["i2c"]),
                 ["I2C_IC_CON", "I2C_IC_TAR", "I2C_IC_DATA_CMD", "I2C_IC_RAW_INTR_STAT", "I2C_IC_ENABLE", "I2C_IC_FS_SPKLEN"],
                 ["i2c_init()", "i2c_write_blocking()", "i2c_read_blocking()", "i2c_write_timeout_us()", "i2c_read_timeout_us()", "gpio_set_function()"],
                 ["PICO_ERROR_GENERIC（无 ACK/总线错误时返回）", "PICO_ERROR_TIMEOUT（带超时 API 超时）", "i2c_write_blocking 返回字节数小于预期（从机 NACK）", "SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复）", "gpio_set_function 未设为 GPIO_FUNC_I2C 导致无波形"],
                 "I2C 引脚必须调用 gpio_set_function(pin, GPIO_FUNC_I2C) 并启用上拉（外部 4.7k 更稳）；i2c_init() 设置 100k/400k 波特率；阻塞 API 在异常时会卡住，量产代码用带 timeout 版本。",
                 _add_cmds(key, "picotool info -a build/blink.uf2", "openocd -f interface/cmsis-dap.cfg -f target/" + ("rp2350" if key == "rp2350" else "rp2040") + ".cfg")),
        "spi": B("SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）", _extract_pins(key, r"SPI|SCK|MOSI|MISO|CS", p["spi"]),
                 ["SPI_SSPCR0", "SPI_SSPCR1", "SPI_SSPDR", "SPI_SSPSR", "SPI_SSPCPSR"],
                 ["spi_init()", "spi_write_blocking()", "spi_read_blocking()", "spi_write_read_blocking()", "spi_set_format()", "spi_set_baudrate()"],
                 ["SPI 发送前未拉低 CS（需 GPIO 手动管理）", "CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF", "spi_init() 时钟超过从机上限（Flash 常见 40–80 MHz，屏常 10–40 MHz）", "PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误）", "DMA 与 CPU 同时访问 SPI 导致数据错位"],
                 "pico-sdk 的 SPI 默认 8-bit MSB first；spi_init() 后必须手动 gpio_put(cs, 0/1) 控制片选；多从机各占一个 CS 引脚并避免共用 MISO 冲突；QSPI Flash 的 GPIO 不得外接。",
                 _add_cmds(key, "picotool info -a build/blink.uf2", "minicom -D /dev/ttyACM0 -b 115200")),
        "uart": B("UART0/UART1（可映射到多组 GPIO）", _extract_pins(key, r"UART|TX|RX", p["uart"]),
                  ["UART_UARTDR", "UART_UARTFR", "UART_UARTIBRD", "UART_UARTFBRD", "UART_UARTLCR_H", "UART_UARTCR"],
                  ["uart_init()", "uart_set_baudrate()", "uart_puts()", "uart_putc()", "uart_getc()", "uart_is_readable()"],
                  ["uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出", "UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节", "波特率误差（uart_set_baudrate 使用 48 MHz 外设时钟计算）", "TX/RX 未交叉或未共地导致无日志/乱码", "UART0 默认用于 BOOTSEL/日志，外设优先 UART1"],
                  "pico-sdk 默认 UART0 通过 USB CDC 输出日志时需保留 stdio USB；外接串口模块时 TX/RX 交叉、共地，3.3V 电平；接收用中断/轮询或 PIO 扩展。",
                  _add_cmds(key, "cmake -G Ninja -B build -DPICO_BOARD=" + ("pico2" if key == "rp2350" else "pico") + " -DPICO_SDK_PATH=$PICO_SDK_PATH", "ninja -C build")),
        "can": B("无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器", p["can"],
                 MCP_REGS,
                 ["spi_init()", "spi_write_read_blocking()", "spi_write_blocking()", "gpio_put()（CS/INT）", "mcp2515_reset()（外置驱动）", "mcp2515_send_message()（外置驱动）"],
                 ["MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或 8 MHz 晶振未起振）", "CANINTF.TX0IF/RX0IF 未清导致中断重复", "EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错）", "SPI CPOL/CPHA 或 CS 时序不匹配导致配置寄存器写不进", "INT 引脚未接或未配置边沿中断导致丢帧"],
                 "无内置 CAN 时使用 SPI 外接 MCP2515（8 MHz 晶振）与 3.3V CAN 收发器，INT 接 GPIO 下降沿中断；两端 120Ω 终端、共地；PIO 软 CAN 仅适合低速实验，不用于量产。",
                 _add_cmds(key, "picotool load -x build/blink.uf2", "openocd -f interface/cmsis-dap.cfg -f target/" + ("rp2350" if key == "rp2350" else "rp2040") + ".cfg")),
    }


BUS["rp2040"] = _rp_bus("rp2040")
BUS["rp2350"] = _rp_bus("rp2350")

# ===================================================================== nRF52 / 53 / 54
NRF_COMMON_APIS = {
    "i2c": ["nrfx_twim_init()", "nrfx_twim_enable()", "nrfx_twim_tx()", "nrfx_twim_rx()", "nrfx_twim_disable()", "i2c_transfer()（Zephyr）"],
    "spi": ["nrfx_spim_init()", "nrfx_spim_xfer()", "nrfx_spim_uninit()", "spi_transceive()（Zephyr）", "nrfx_spim_abort()"],
    "uart": ["nrfx_uarte_init()", "nrfx_uarte_tx()", "nrfx_uarte_rx()", "nrfx_uarte_tx_abort()", "uart_tx()（Zephyr）", "uart_poll_in()（Zephyr）"],
    "can": ["nrfx_spim_init()", "nrfx_spim_xfer()", "mcp2515_reset()（外置驱动）", "mcp2515_set_bitrate()（外置驱动）", "mcp2515_send_message()（外置驱动）"],
}
NRF_ERRS = {
    "i2c": ["NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）", "NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）", "NRF_ERROR_BUSY（TWIM 传输进行中）", "NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）", "TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位"],
    "spi": ["NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）", "NRF_ERROR_INVALID_STATE（SPIM 未初始化）", "NRF_ERROR_BUSY（SPIM 传输未结束）", "SPIM EVENTS_ENDRX 未触发（未清事件/未使能）", "EasyDMA 缓冲位于不可访问 RAM 区域"],
    "uart": ["NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）", "NRF_ERROR_INVALID_STATE（UARTE 未初始化）", "NRF_ERROR_BUSY（UARTE TX/RX 未完成）", "UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK", "NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）"],
    "can": ["MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）", "NRF_ERROR_BUSY（SPIM 事务未结束就读结果）", "MCP2515 CANINTF.TX0IF/RX0IF 未清", "MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）", "INT 引脚未配置 GPIOTE 中断导致丢帧"],
}


def _nrf_bus(key):
    inst_map = {
        "nrf52": {
            "i2c": "TWIM0/TWIM1（EasyDMA）",
            "spi": "SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）",
            "uart": "UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）",
        },
        "nrf53": {
            "i2c": "TWIM0–TWIM3（应用核，按封装/PS）",
            "spi": "SPIM0–SPIM4（应用核，按封装/PS）",
            "uart": "UARTE0/UARTE1（应用核，按封装/PS）",
        },
        "nrf54": {
            "i2c": "TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree",
            "spi": "SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree",
            "uart": "UARTE 实例按 nRF54 PS/Devicetree",
        },
    }[key]
    notes = {
        "nrf52": "TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1；低功耗场景关闭未用外设时钟。",
        "nrf53": "nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设。",
        "nrf54": "nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 配置；EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟。",
    }[key]
    can_note = {
        "nrf52": "外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件；经 3.3V CAN 收发器接入总线，两端 120Ω 终端。",
        "nrf53": "外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件；经 3.3V CAN 收发器接入总线，两端 120Ω 终端。",
        "nrf54": "外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由；经 3.3V CAN 收发器接入总线，两端 120Ω 终端。",
    }[key]
    return {
        "i2c": B(inst_map["i2c"],
                 _extract_pins(key, r"I2C|SDA|SCL|TWIM", [{"nrf52": "P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口）", "nrf53": "P0.25 SDA / P0.26 SCL（DK 扩展口 TWIM1 按板级）", "nrf54": "TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree"}[key]]),
                 ["TWIM_TASKS_STARTTX", "TWIM_TASKS_STARTRX", "TWIM_EVENTS_TXSTARTED", "TWIM_EVENTS_RXSTARTED", "TWIM_ENABLE", "TWIM_PSEL.SDA", "TWIM_PSEL.SCL", "TWIM_FREQUENCY", "TWIM_ERRORSRC"],
                 list(NRF_COMMON_APIS["i2c"]), list(NRF_ERRS["i2c"]), notes,
                 _add_cmds(key, "west build -t menuconfig", "west build -d build/" + ("nrf54l15dk" if key == "nrf54" else ("nrf5340dk" if key == "nrf53" else "nrf52840dk")) + " -p always")),
        "spi": B(inst_map["spi"],
                 _extract_pins(key, r"SPI|SCK|MOSI|MISO|CS", [{"nrf52": "P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）", "nrf53": "DK 扩展排针 P0.25–P0.29（SPIM 按板级）", "nrf54": "SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图"}[key]]),
                 ["SPIM_ENABLE", "SPIM_PSEL.SCK", "SPIM_PSEL.MOSI", "SPIM_PSEL.MISO", "SPIM_PSEL.CSN", "SPIM_FREQUENCY", "SPIM_TXD.PTR", "SPIM_RXD.PTR", "SPIM_EVENTS_ENDRX"],
                 list(NRF_COMMON_APIS["spi"]), list(NRF_ERRS["spi"]), notes,
                 _add_cmds(key, "west build -t menuconfig", "nrfutil device list")),
        "uart": B(inst_map["uart"],
                  _extract_pins(key, r"UART|TX|RX|串口", [{"nrf52": "P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）", "nrf53": "P0.20 TX / P0.22 RX（DK 扩展口按板级）", "nrf54": "UARTE TX/RX 按 nrf54l15dk 原理图"}[key]]),
                  ["UARTE_ENABLE", "UARTE_PSEL.TXD", "UARTE_PSEL.RXD", "UARTE_PSEL.CTS", "UARTE_PSEL.RTS", "UARTE_BAUDRATE", "UARTE_TXD.PTR", "UARTE_RXD.PTR", "UARTE_ERRORSRC"],
                  list(NRF_COMMON_APIS["uart"]), list(NRF_ERRS["uart"]), notes,
                  _add_cmds(key, "west build -t menuconfig", "minicom -D /dev/ttyACM0 -b 115200")),
        "can": B("无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器",
                 _extract_pins(key, r"SPI|SCK|MOSI|MISO|CS", [{"nrf52": "P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE", "nrf53": "DK 扩展口 SPIM 引脚外接 MCP2515 + INT", "nrf54": "SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT"}[key]]),
                 MCP_REGS, list(NRF_COMMON_APIS["can"]), list(NRF_ERRS["can"]), can_note,
                 _add_cmds(key, "west build -t menuconfig", "nrfjprog --ids")),
    }

BUS["nrf52"] = _nrf_bus("nrf52")
BUS["nrf53"] = _nrf_bus("nrf53")
BUS["nrf54"] = _nrf_bus("nrf54")

# ===================================================================== AVR / ATmega
AVR_UART = {
    "atmega328p": ["UCSR0A", "UCSR0B", "UCSR0C", "UBRR0L", "UBRR0H", "UDR0"],
    "atmega2560": ["UCSR0A", "UCSR0B", "UCSR0C", "UBRR0L", "UBRR0H", "UDR0"],
    "atmega32u4": ["UCSR1A", "UCSR1B", "UCSR1C", "UBRR1L", "UBRR1H", "UDR1"],
    "attiny": ["USART0_CTRLA", "USART0_CTRLB", "USART0_BAUD", "USART0_TXDATAL", "USART0_RXDATAL", "USART0_STATUS"],
    "avr-other": ["USART0_CTRLA", "USART0_CTRLB", "USART0_BAUDL", "USART0_TXDATAL", "USART0_RXDATAL", "USART0_STATUS"],
}
AVR_UART_APIS = {
    "atmega328p": ["Serial.begin()", "Serial.write()", "Serial.available()", "Serial.read()", "UCSR0B |= (1 << RXEN0) | (1 << TXEN0)", "UDR0 = data"],
    "atmega2560": ["Serial.begin()", "Serial1.begin()", "Serial.write()", "Serial.available()", "UCSR0B/1B/2B/3B 使能", "UDR0/1/2/3 读写"],
    "atmega32u4": ["Serial.begin()（USB CDC）", "Serial1.begin()（USART1）", "Serial1.write()", "Serial1.available()", "UCSR1B 使能", "UDR1 读写"],
    "attiny": ["SoftwareSerial（ATtiny85 软串口）", "USART0_CTRLA/CTRLB（ATtiny1616）", "USART0_BAUD", "USART0_TXDATAL", "USART0_RXDATAL", "USART0_STATUS"],
    "avr-other": ["USART0_CTRLA/CTRLB", "USART0_BAUDL/H", "USART0_TXDATAL", "USART0_STATUS", "Serial.begin()（Arduino core）", "Serial1/2/3（多串口型号）"],
}
AVR_CAN = MCP_REGS
AVR_CAN_APIS = ["SPI.begin()", "SPI.transfer()", "mcp2515_reset()（外置驱动）", "mcp2515_setBitrate()（外置驱动）", "mcp2515_sendMessage()（外置驱动）", "mcp2515_readMessage()（外置驱动）"]
AVR_CAN_ERRS = ["MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）", "CANINTF.TX0IF/RX0IF 未清导致重复中断", "EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）", "SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败", "INT 引脚未接或未开外部中断导致丢帧"]


def _avr_bus(key):
    if key == "avr-toolchain":
        pins_i2c = ["ISP/UPDI 编程口与目标 I2C 排针（按目标板）", "AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准"]
        pins_spi = ["ISP 6-pin：MISO=PB4、MOSI=PB3、SCK=PB5（ATmega328P/ATmega2560/ATtiny85）", "10-pin ISP 转接板对应 MISO/MOSI/SCK/RESET/VCC/GND"]
        pins_uart = ["USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地", "Bootloader 下载串口（Arduino CLI / avrdude arduino）"]
        pins_can = ["目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器"]
        return {
            "i2c": B("工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪验证",
                     pins_i2c, ["按目标型号 TWI/USI 寄存器", "TWBR/TWCR/TWSR（经典 AVR）", "USICR/USISR/USIDR（USI 型号）"],
                     ["avr-gcc -mmcu=...", "avr-objcopy -O ihex", "avrdude -U flash:w:...:i", "逻辑分析仪 decode I2C", "目标 TWI 驱动 API"],
                     ["avrdude: Device signature = 0x000000（ISP 接线/供电或目标型号选错）", "工具链 -mmcu 与目标芯片不一致导致寄存器地址错", "烧录后 I2C 无波形（固件未使能 TWI/引脚复用）", "USB-TTL 电平/共地问题导致串口日志缺失"],
                     "支撑 I2C 开发时先用 avr-gcc/avrdude 把最小 I2C 扫描固件烧进目标板，再用逻辑分析仪/串口确认 SDA/SCL 上拉与地址；熔丝/时钟配置会影响 I2C 时序，先核对 F_CPU。",
                     _add_cmds(key, "avr-gcc --version", "avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h")),
            "spi": B("ISP 下载复用 SPI 引脚；目标 SPI 外设按具体 AVR 型号使用",
                     pins_spi, ["ISP：MISO/MOSI/SCK/RESET", "SPCR", "SPSR", "SPDR", "目标 USI：USICR/USISR/USIDR"],
                     ["avrdude -c usbasp / -c arduino", "avr-gcc -mmcu=...", "SPI.begin()", "SPI.transfer()", "SPDR 读写"],
                     ["avrdude: stk500_getsync(): not in sync（波特率/复位/端口错）", "avrdude: initialization failed, rc=-1（ISP 接线/供电）", "ISP SCK 过快导致目标无法应答（avrdude -B 降速）", "目标 SPI 与外设引脚方向/CS 配置错"],
                     "ISP 下载使用 SPI 引脚但由编程器驱动：目标板上的 SPI 外设不得强拉这些引脚；avrdude 提示签名/握手失败时先降 SCK（-B 4/8）并检查 RESET 10k 上拉。",
                     _add_cmds(key, "avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i", "avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i")),
            "uart": B("工具链使用 UART Bootloader / 串口日志验证；目标 UART 按具体型号",
                      pins_uart, ["SCON/SBUF（8051 不适用本工具链）", "UCSR0A/B/C、UBRR0L/H、UDR0（ATmega）", "USART 目标寄存器按型号"],
                      ["avrdude -c arduino -P /dev/ttyUSB0", "pio device monitor", "arduino-cli monitor", "picocom -b 115200 /dev/ttyUSB0", "Serial.write()"],
                      ["avrdude: stk500_getsync(): not in sync: resp=0x00（自动复位/波特率/端口）", "串口乱码（F_CPU 与 UBRR 不匹配或晶振 fuse 错）", "设备节点权限不足（/dev/ttyUSB0 dialout 组）", "USB-TTL 3.3V/5V 电平与目标板不匹配"],
                      "UART 既是 Bootloader 下载通道也是日志/总线调试通道；先用 115200 8N1 确认能收到启动日志，再核对 avrdude 端口与复位方式（DTR/手动复位）。",
                      _add_cmds(key, "pio device monitor -b 115200", "minicom -D /dev/ttyUSB0 -b 115200")),
            "can": B("工具链不绑定 CAN 控制器：外置 MCP2515 通过目标 SPI 驱动，用串口/CAN 分析仪验证",
                     pins_can, MCP_REGS, AVR_CAN_APIS, AVR_CAN_ERRS,
                     "CAN 验证需目标 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V/5V 兼容收发器；烧录前确认熔丝 F_CPU 与 SPI 时序，烧录后用 candump/分析仪确认 500 kbit/s 报文。",
                     _add_cmds(key, "avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i", "avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i")),
        }
    uart_regs = AVR_UART[key]
    uart_apis = AVR_UART_APIS[key]
    pins_i2c = {
        "atmega328p": ["A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉）", "可选软件 I2C：任意 GPIO 位操作"],
        "atmega2560": ["D20/PD1 SDA / D21/PD0 SCL（TWI 硬件 I2C，需上拉）"],
        "atmega32u4": ["D2/PD1 SDA / D3/PD0 SCL（TWI 硬件 I2C，需上拉）"],
        "attiny": ["ATtiny85：PB0 SDA(USI) / PB2 SCL(USI)（软件/USI I2C）", "ATtiny1616：PC2 SDA / PC3 SCL（TWI0，按 DS）"],
        "avr-other": ["ATmega1284P PC0 SCL / PC1 SDA（TWI）；ATmega4809 PA2 SDA / PA3 SCL（TWI0）"],
    }[key]
    pins_spi = {
        "atmega328p": ["D13/PB5 SCK / D11/PB3 MOSI / D12/PB4 MISO / D10/PB2 SS（SPI 硬件）"],
        "atmega2560": ["D52/PB1 SCK / D51/PB2 MOSI / D50/PB3 MISO / D53/PB0 SS（SPI 硬件）", "ICSP 6-pin 复用同一组 SPI 引脚"],
        "atmega32u4": ["D15/PB1 SCK / D16/PB2 MOSI / D14/PB3 MISO / D17/PB0 SS（SPI 硬件）"],
        "attiny": ["ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI）", "ATtiny1616：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0，按 DS）"],
        "avr-other": ["ATmega1284P：PB7 SCK / PB5 MOSI / PB6 MISO / PB4 SS（SPI）", "ATmega4809：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0）"],
    }[key]
    pins_uart = {
        "atmega328p": ["D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设）"],
        "atmega2560": ["D1/TX0(PE1) / D0/RX0(PE0)（USART0）；D18/TX1(PD3) / D19/RX1(PD2)；D16/TX2/PH1、D17/RX2/PH0；D14/TX3/PJ1、D15/RX3/PJ0"],
        "atmega32u4": ["D3/TXD1(PD3) / D2/RXD1(PD2)（USART1；D0/D1 为 USB D-/D+ 不可作 USART1）"],
        "attiny": ["ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS）"],
        "avr-other": ["ATmega1284P：PD1 TX0 / PD0 RX0（USART0）；PD3 TX1 / PD2 RX1（USART1）", "ATmega4809：PB2 TX / PB3 RX（USART0，按 DS）"],
    }[key]
    pins_can = {
        "atmega328p": ["SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器"],
        "atmega2560": ["SPI（D52/D51/D50）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器"],
        "atmega32u4": ["SPI（D15/D16/D14）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器"],
        "attiny": ["USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM）"],
        "avr-other": ["ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚使用"],
    }[key]
    can_inst = "无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器"
    can_regs = AVR_CAN
    can_apis = AVR_CAN_APIS
    can_errs = AVR_CAN_ERRS
    if key == "avr-other":
        can_inst = "AT90CAN128 内置 CAN 控制器；其余 AVR 型号需 SPI 外接 MCP2515 + CAN 收发器"
        can_regs = ["CANGCON", "CANGSTA", "CANBT1", "CANBT2", "CANBT3", "CANSTMOB", "CANCDMOB", "CANPAGE", "MCP2515 CANCTRL/CNF1-3"]
    return {
        "i2c": B({
            "atmega328p": "TWI0（兼容 I2C，最高 400 kHz）",
            "atmega2560": "TWI0（兼容 I2C，最高 400 kHz）",
            "atmega32u4": "TWI0（兼容 I2C，最高 400 kHz）",
            "attiny": "USI（ATtiny85，软件/USI 实现 I2C）或 TWI0（ATtiny1616/3216）",
            "avr-other": "TWI0（ATmega1284P/ATmega4809）或 USI（tinyAVR 1/2-series）",
        }[key], _extract_pins(key, r"I2C|SDA|SCL|TWI|USI", pins_i2c),
                 ["TWBR", "TWSR", "TWAR", "TWDR", "TWCR", "TWAMR"] if key != "attiny" else ["USICR", "USISR", "USIDR", "USIBR", "DDRB", "PORTB"],
                 ["Wire.begin()", "Wire.beginTransmission()", "Wire.endTransmission()", "Wire.requestFrom()", "Wire.read()", "TWBR = 72; TWCR = (1 << TWEN) | (1 << TWSTA) | (1 << TWINT)"],
                 ["TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）", "TWSR 状态 0x48：SLA+R 收到 NACK", "TWSR 状态 0x38：多主仲裁丢失", "TWINT 未清/未轮询导致总线挂起", "SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足"],
                 "TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算）；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0；每次操作后查 TWSR 状态码而不是只轮询 TWINT。",
                 _add_cmds(key, "avrdude -c arduino -P /dev/ttyUSB0 -p " + {"atmega328p": "m328p", "atmega2560": "m2560", "atmega32u4": "m32u4", "attiny": "t85", "avr-other": "m4809"}[key] + " -U flash:w:firmware.hex:i")),
        "spi": B({
            "atmega328p": "SPI0（主机/从机，最高 F_CPU/2）",
            "atmega2560": "SPI0（主机/从机，最高 F_CPU/2）",
            "atmega32u4": "SPI0（主机/从机，最高 F_CPU/2）",
            "attiny": "USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）",
            "avr-other": "SPI0（ATmega1284P/ATmega4809）或 USI（tinyAVR）",
        }[key], _extract_pins(key, r"SPI|SCK|MOSI|MISO|CS", pins_spi),
                 ["SPCR", "SPSR", "SPDR"] if key != "attiny" else ["USICR", "USISR", "USIDR", "DDRB", "PORTB"],
                 ["SPI.begin()", "SPI.beginTransaction()", "SPI.transfer()", "SPI.endTransaction()", "SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0)", "SPDR = 0x9F"],
                 ["SPIF 未轮询/未读 SPSR 导致数据传输错位", "SS 引脚被配置为输入且被拉低导致主机模式失效（MODF）", "CPOL/CPHA 与从机不一致导致读回 0x00/0xFF", "SPI 时钟超过从机上限或走线过长", "多从机 CS 未独立控制导致数据冲突"],
                 "SPI 主机需把 SS 配置为输出或软件控制 CS；SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR；每次传输后轮询 SPSR.SPIF 并读 SPDR；3.3V 从机接 5V AVR 时需电平转换或分压。",
                 _add_cmds(key, "avrdude -c usbasp -p " + {"atmega328p": "m328p", "atmega2560": "m2560", "atmega32u4": "m32u4", "attiny": "t85", "avr-other": "m1284p"}[key] + " -U flash:w:firmware.hex:i")),
        "uart": B({
            "atmega328p": "USART0（同步/异步，RS485 需外接收发器）",
            "atmega2560": "USART0–USART3（4 路）",
            "atmega32u4": "USART1（D2/D3）+ USB CDC（Serial）",
            "attiny": "ATtiny85 无硬件 UART（软件串口）；ATtiny1616 有 USART0",
            "avr-other": "USART0（ATmega1284P 另有 USART1；ATmega4809 有 USART0–3）",
        }[key], _extract_pins(key, r"UART|USART|TX|RX|串口", pins_uart),
                 uart_regs, uart_apis,
                 ["UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复", "UART 帧错误/数据溢出（DOR）未读 UDR 清标志", "UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码", "TX/RX 未交叉或未共地导致无输出", "USART 多机模式（MPCM）地址位配置错导致从机不应答"],
                 "异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频建议换晶振或用同步模式）；RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换；中断中只做收发缓冲，解析放主循环。",
                 _add_cmds(key, "pio device monitor -b 115200", "picocom -b 115200 /dev/ttyUSB0")),
        "can": B(can_inst, _extract_pins(key, r"SPI|SCK|MOSI|MISO|CS|CAN|MCP2515", pins_can), can_regs, can_apis, can_errs,
                 ("AT90CAN128 内置 CAN 控制器需配置 CANBT1-3 位定时、CANPAGE 邮箱与 CANIE 中断；其余 AVR 用 MCP2515 SPI。"
                  if key == "avr-other" else
                  "AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断；CAN 总线两端各 120Ω 终端，共地。"),
                 _add_cmds(key, "avrdude -c usbasp -p " + {"atmega328p": "m328p", "atmega2560": "m2560", "atmega32u4": "m32u4", "attiny": "t85", "avr-other": "m1284p"}[key] + " -U flash:w:firmware.hex:i")),
    }


for _k in ("atmega328p", "atmega2560", "atmega32u4", "attiny", "avr-other", "avr-toolchain"):
    BUS[_k] = _avr_bus(_k)

# ===================================================================== 8051 / STC
def _mcs51_bus(key):
    if key == "mcs51-toolchain":
        pins_uart = ["USB-TTL TX → 单片机 P3.0(RXD)", "USB-TTL RX → 单片机 P3.1(TXD)", "USB-TTL GND ↔ 目标板 GND"]
        pins_spi = ["AT89S51/52 ISP：MOSI=P1.5、MISO=P1.4、SCK=P1.7、RESET", "STC15/STC8 硬件 SPI：P1.2–P1.5 或 P_SW 重映射（按型号）"]
        pins_i2c = ["软件 I2C：任意两组 GPIO（常用 P1.5/P1.6）", "STC8 硬件 I2C：SDA/SCL 按 P_SW2/P_SW3 重映射"]
        pins_can = ["目标 SPI 外接 MCP2515 + CAN 收发器（8051 无内置 CAN 标配）"]
        return {
            "i2c": B("工具链不绑定单一控制器：软件模拟或 STC8 硬件 I2C 按目标型号",
                     pins_i2c, ["P1（软件位操作）", "P2/P3（备用软件口）", "STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD"],
                     ["软件 I2C 起始/停止/应答函数", "sdcc -mmcs51 --model-large", "Keil C51 编译/下载", "STC-ISP 串口下载", "stcgal -P stc8"],
                     ["STC-ISP 检测不到目标（未冷启动/TX/RX 未交叉/COM 口错）", "stcgal: Failed to communicate with the MCU（波特率过高或冷启动时机）", "软件 I2C 无 ACK（上拉缺失/延时不足/从机地址错）", "SDCC/Keil SFR 头文件与目标型号不一致"],
                     "8051 开发先用工具链编译最小 I2C 扫描固件并经串口/USB 下载，再用逻辑分析仪/串口确认波形；STC 系列下载需冷启动，RX/TX 必须交叉。",
                     _add_cmds(key, "sdcc --version", "stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex")),
            "spi": B("下载/烧录接口：AT89S51 SPI ISP；STC8/STC15 硬件 SPI 按型号；经典 51 为软件 SPI",
                     pins_spi, ["SPCTL", "SPSTAT", "SPDAT", "P_SW1/P_SW2（STC 重映射）", "AT89S51 ISP：P1.5/P1.4/P1.7"],
                     ["sdcc -mmcs51 --model-large", "packihx", "stcgal -P stc8", "STC-ISP GUI", "SPI 软件位操作函数"],
                     ["stcgal: No response, check wiring（P3.0/P3.1 接反或未共地）", "STC-ISP 下载校验失败（降低波特率/换 USB-TTL）", "AT89S51 ISP 接线/供电异常导致 signature 0x000000", "目标 SPI 引脚被 P_SW 重映射到预期之外"],
                     "ISP 下载与目标 SPI 外设共用引脚时要避免外围电路拉偏电平；STC 下载优先用稳定 USB-TTL 与 9600/19200 波特率，冷启动前先确认 COM 口。",
                     _add_cmds(key, "stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex", "stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex")),
            "uart": B("UART 是 8051 工具链的下载与日志主通道（STC 串口 ISP / BSL）",
                      pins_uart, ["SCON", "SBUF", "PCON", "TMOD", "TH1", "TL1", "TR1", "TI", "RI"],
                      ["sdcc -mmcs51 --model-large", "stcgal -P stc8 -p /dev/ttyUSB0", "STC-ISP GUI", "Keil C51", "串口助手 picocom/minicom", "uart_isr() __interrupt(4)"],
                      ["stcgal: ERROR: Failed to communicate with the MCU（未冷启动/波特率）", "STC-ISP 一直检测目标单片机（USB-TTL 接反/驱动）", "串口乱码（定时器重装值/时钟频率错）", "SDCC: error 101: cannot open file（编译路径错）"],
                      "8051 UART 下载要求 TX/RX 交叉、共地、冷启动上电；下载完成后同一串口可作日志输出，注意 SCON 的 TI/RI 在中断与轮询中的清零方式。",
                      _add_cmds(key, "stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex", "picocom -b 115200 /dev/ttyUSB0")),
            "can": B("8051 工具链不绑定 CAN 控制器：通过 SPI/GPIO 外接 MCP2515，需目标程序支持",
                     pins_can, MCP_REGS, ["SPI 软件/硬件读写", "mcp2515_reset()（自写驱动）", "mcp2515_set_bitrate()（自写驱动）", "mcp2515_send_message()（自写驱动）"],
                     ["MCP2515 SPI 读回 0xFF（接线/供电/晶振）", "CANINTF.TX0IF/RX0IF 未清导致重复中断", "EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）", "stcgal 下载失败与 CAN 无关但需先保证固件烧录成功"],
                     "工具链层面先用 stcgal/STC-ISP 烧录支持 MCP2515 的固件，再用 CAN 分析仪确认 500 kbit/s 报文；MCP2515 需 8 MHz 晶振与 3.3V/5V 兼容收发器。",
                     _add_cmds(key, "sdcc -mmcs51 --model-large -o firmware.ihx main.c", "stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex")),
        }
    if key == "classic51":
        uart_regs = ["SCON", "SBUF", "PCON", "TMOD", "TH1", "TL1", "TR1", "TI", "RI"]
        spi_regs = ["P1（软件 SPI 位操作）", "P3（AT89S51 ISP：P1.5/P1.4/P1.7）"]
        i2c_regs = ["P1（软件 SDA/SCL 位操作）", "P3（备用软件口）"]
        uart_inst = "UART1（P3.0 RXD / P3.1 TXD，Timer1 产生波特率）"
        spi_inst = "无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口"
        i2c_inst = "无硬件 I2C：软件模拟 I2C（任意 GPIO）"
        can_inst = "无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器"
        pins_i2c = ["P1.5 软件 SCL / P1.6 软件 SDA（示例，需上拉）", "任意准双向 GPIO 均可软件 I2C"]
        pins_spi = ["P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚）", "软件 SPI 可用 P3.0/P3.1/P3.2（需自行位操作）"]
        pins_uart = ["P3.0/RXD（串口接收/下载）", "P3.1/TXD（串口发送/下载）"]
        pins_can = ["P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器"]
        uart_errs = ["TI/RI 未清零导致串口中断重复进入或发送卡死", "波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600）", "串口 TX/RX 未交叉/未共地导致无输出", "SM2 多机通信位误置导致从机不响应"]
        spi_errs = ["软件 SPI 时序延时不匹配/CS 未拉低导致数据错", "P1 准双向口写入前未置 1 导致读回异常", "AT89S51 ISP 接线/供电异常导致下载签名 0x000000", "5V 从机与 3.3V 电平混用时未做电平转换"]
        i2c_errs = ["软件 I2C 无 ACK（上拉缺失/从机地址错/延时不足）", "SDA 被拉低未发 9 个 SCL 恢复导致总线卡死", "准双向口 P1 外部上拉不足导致高电平建立失败", "软件延时受中断影响导致时序抖动"]
        can_errs = ["MCP2515 SPI 读回 0xFF（软件 SPI 接线/供电/晶振）", "CANINTF.TX0IF/RX0IF 未清导致重复中断", "EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）", "软件 SPI 速率过慢或延时过长导致 MCP2515 配置失败"]
        i2c_apis = ["i2c_start()", "i2c_write()", "i2c_read()", "软件延时 i2c_delay()", "P1 位操作 SDA/SCL", "sdcc/Keil 下载验证"]
        spi_apis = ["SPI 初始化（软件位操作）", "spi_transfer()", "P1 位操作 MOSI/MISO/SCK", "CS GPIO 控制", "AT89S51 ISP 下载", "sdcc/Keil 下载验证"]
    else:
        # STC89 / STC15 / STC8
        if key == "stc89":
            uart_regs = ["SCON", "SBUF", "PCON", "TMOD", "TH1", "TL1", "TR1", "TI", "RI", "AUXR", "T2CON", "TH2", "TL2"]
            spi_regs = ["P1/P2（软件 SPI 位操作）", "P3（下载口复用）"]
            i2c_regs = ["P1（软件 SDA/SCL 位操作）", "P2（备用软件口）"]
            uart_inst = "UART1（P3.0 RXD / P3.1 TXD；Timer1/Timer2 波特率，兼 STC-ISP 下载）"
            spi_inst = "无硬件 SPI：软件 SPI（SPI 屏/Flash 需软件驱动）"
            i2c_inst = "无硬件 I2C：软件模拟 I2C（AT24C02/OLED 常用）"
            can_inst = "无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器"
            pins_i2c = ["P1.5 软件 SCL / P1.6 软件 SDA（AT24C02/OLED 示例）", "任意准双向 GPIO 可软件 I2C，需 4.7k 上拉"]
            pins_spi = ["P1.5 MOSI / P1.4 MISO / P1.7 SCK（软件 SPI 示例）", "P3.0/P3.1 复用下载/串口，不建议作 SPI"]
            pins_uart = ["P3.0/RXD（STC-ISP 下载/串口接收）", "P3.1/TXD（STC-ISP 下载/串口发送）"]
            pins_can = ["P1/P2 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器"]
            uart_errs = ["STC-ISP 检测不到目标/一直“正在检测”（需冷启动断电再上电、TX/RX 交叉）", "串口乱码（6T/12T 模式与定时器初值不匹配、晶振频率错）", "TI/RI 未清导致中断重复/发送阻塞", "下载失败/校验错误（波特率过高，换 9600/19200）"]
            spi_errs = ["软件 SPI 时序/CS 未按从机手册控制", "P0 开漏口未加上拉导致高电平失败", "5V/3.3V 电平不匹配导致 SPI Flash/屏不响应", "P3.0/P3.1 被下载/串口占用导致冲突"]
            i2c_errs = ["软件 I2C 无 ACK（上拉缺失/地址错/延时不足）", "SDA 被从机拉低导致总线死锁（需 9 个 SCL 恢复）", "准双向口外部上拉不足/长线电容过大", "STC-ISP 下载时 P3.0/P3.1 与 UART 外设冲突"]
            can_errs = ["MCP2515 SPI 读回 0xFF（软件 SPI 接线/供电/晶振）", "CANINTF.TX0IF/RX0IF 未清导致重复中断", "EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）", "软件 SPI 时钟过慢导致 MCP2515 寄存器配置不完整"]
        elif key == "stc15":
            uart_regs = ["SCON", "SBUF", "AUXR", "T2H", "T2L", "S2CON", "S2BUF", "S3CON", "S3BUF", "S4CON", "S4BUF", "P_SW1", "P_SW2"]
            spi_regs = ["SPCTL", "SPSTAT", "SPDAT", "P_SW1", "P_SW2"]
            i2c_regs = ["P1（软件 SDA/SCL 位操作）", "P_SW1/P_SW2（外设重映射）"]
            uart_inst = "UART1（P3.0/P3.1）+ 扩展 UART2–UART4（按 STC15W4K 等型号）"
            spi_inst = "硬件 SPI（SPCTL/SPSTAT/SPDAT，引脚 P_SW 重映射）"
            i2c_inst = "软件 I2C 为主（按具体型号确认是否带硬件 I2C）"
            can_inst = "无内置 CAN：SPI 外接 MCP2515 + CAN 收发器"
            pins_i2c = ["P1.5 软件 SCL / P1.6 软件 SDA（需上拉）", "硬件 I2C 有无与引脚按 STC15 具体型号手册/ P_SW 配置"]
            pins_spi = ["P1.2 SS / P1.3 MOSI / P1.4 MISO / P1.5 SCK（SPI 一组映射）", "SPI 引脚可由 P_SW1/P_SW2 重映射，按 STC15 手册"]
            pins_uart = ["P3.0/RXD、P3.1/TXD（UART1 下载/日志）", "UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 配置"]
            pins_can = ["硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器"]
            uart_errs = ["STC-ISP 下载失败（冷启动/波特率/COM 口选错）", "1T 模式定时初值按 12T 算导致波特率偏 12 倍", "UART2–4 未配置 S2CON/S3CON/S4CON 或引脚未重映射", "TI/RI 未清导致中断重复/发送卡死"]
            spi_errs = ["SPI 无输出（SPCTL 使能/主从位/引脚 P_SW 映射错）", "SPSTAT 标志未清导致传输阻塞", "CPOL/CPHA 与从机模式不匹配", "下载口 P3.0/P3.1 与 SPI 外设冲突"]
            i2c_errs = ["软件 I2C 无 ACK（上拉缺失/地址错/延时不足）", "SDA 被拉低导致总线死锁", "若型号带硬件 I2C，相关 SFR/中断未配置", "1T 模式延时变化导致软件时序漂移"]
            can_errs = ["MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）", "CANINTF.TX0IF/RX0IF 未清导致重复中断", "EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）", "SPI 引脚被 P_SW 重映射到与外围不符的端口"]
        else:  # stc8
            uart_regs = ["SCON", "SBUF", "S1CON", "S1BUF", "S2CON", "S2BUF", "S3CON", "S3BUF", "S4CON", "S4BUF", "AUXR", "T4T3M"]
            spi_regs = ["SPCTL", "SPSTAT", "SPDAT", "P_SW2", "P_SW3"]
            i2c_regs = ["I2CCFG", "I2CMSCR", "I2CMSST", "I2CSLCR", "I2CSLST", "I2CSR", "I2CTXD", "I2CRXD", "P_SW2"]
            uart_inst = "UART1–UART4（STC8H 多串口；UART1 复用 P3.0/P3.1 下载/USB）"
            spi_inst = "硬件 SPI（SPCTL/SPSTAT/SPDAT，P_SW2/P_SW3 重映射）"
            i2c_inst = "硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）"
            can_inst = "无内置 CAN 标配：SPI 外接 MCP2515 + CAN 收发器"
            pins_i2c = ["P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射）", "I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册"]
            pins_spi = ["P1.2 SS / P1.3 MOSI / P1.4 MISO / P1.5 SCK（SPI 示例）", "SPI 引脚可由 P_SW2/P_SW3 重映射"]
            pins_uart = ["P3.0/RXD（兼 USB D-）/ P3.1/TXD（兼 USB D+）", "UART2–UART4 引脚按 STC8H 具体型号与 P_SW 配置"]
            pins_can = ["硬件 SPI（或软件 SPI）外接 MCP2515 + CAN 收发器"]
            uart_errs = ["STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式）", "1T 定时器初值按 12T 算导致周期/波特率错", "UART2–4 的 S2CON/S3CON/S4CON 未配置或引脚未重映射", "TI/RI 未清导致中断阻塞/重复发送"]
            spi_errs = ["SPI 无输出（SPCTL 使能位/主从位/P_SW 重映射错）", "SPSTAT 标志未清导致传输等待超时", "CPOL/CPHA 与从机模式不匹配", "P3.0/P3.1 下载/串口与 SPI 外设复用冲突"]
            i2c_errs = ["I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未检查）", "I2C 中断/状态标志未清导致后续传输阻塞", "I2C 引脚未按 P_SW2/P_SW3 重映射到实际排针", "从机地址/读写位或 7-bit 左移格式错"]
            can_errs = ["MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）", "CANINTF.TX0IF/RX0IF 未清导致重复中断", "EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）", "SPI 引脚被 P_SW2/P_SW3 重映射到错误端口"]
        pins_i2c = _extract_pins(key, r"I2C|SDA|SCL", pins_i2c)
        pins_spi = _extract_pins(key, r"SPI|SCK|MOSI|MISO|CS", pins_spi)
        pins_uart = _extract_pins(key, r"UART|TX|RX|串口", pins_uart)
        pins_can = _extract_pins(key, r"SPI|CAN", pins_can)
        if key == "stc8":
            i2c_apis = ["i2c_start()", "i2c_write()", "i2c_read()", "I2CCFG/I2CMSCR/I2CMSST 寄存器操作", "I2C 中断服务函数", "sdcc/Keil 下载验证"]
            spi_apis = ["SPI 初始化（SPCTL）", "spi_transfer()", "SPDAT 读写", "SPSTAT 标志清除", "CS GPIO 控制", "sdcc/Keil 下载验证"]
            i2c_errs = ["I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未检查）", "I2C 中断/状态标志未清导致后续传输阻塞", "I2C 引脚未按 P_SW2/P_SW3 重映射到实际排针", "从机地址/读写位或 7-bit 左移格式错"]
            spi_errs = ["SPI 无输出（SPCTL 使能位/主从位/P_SW 重映射错）", "SPSTAT 标志未清导致传输等待超时", "CPOL/CPHA 与从机模式不匹配", "P3.0/P3.1 下载/串口与 SPI 外设复用冲突"]
        else:
            i2c_apis = ["i2c_start()", "i2c_write()", "i2c_read()", "软件延时 i2c_delay()", "P1 位操作 SDA/SCL", "sdcc/Keil 下载验证"]
            spi_apis = ["SPI 初始化（SPCTL 或软件）", "spi_transfer()", "SPDAT 读写/软件位操作", "SPSTAT 标志清除", "CS GPIO 控制", "sdcc/Keil 下载验证"]
            if key == "stc15":
                i2c_errs = ["软件 I2C 无 ACK（上拉缺失/地址错/延时不足）", "SDA 被拉低导致总线死锁", "若型号带硬件 I2C，相关 SFR/中断未配置", "1T 模式延时变化导致软件时序漂移"]
                spi_errs = ["SPI 无输出（SPCTL 使能/主从位/引脚 P_SW 映射错）", "SPSTAT 标志未清导致传输阻塞", "CPOL/CPHA 与从机模式不匹配", "下载口 P3.0/P3.1 与 SPI 外设冲突"]
    return {
        "i2c": B(i2c_inst, pins_i2c, i2c_regs, i2c_apis, i2c_errs,
                 {"classic51": "软件 I2C 必须保证 P1/P2 准双向口先写 1 再读，外部 4.7k 上拉；用示波器/逻辑分析仪检查 START/ACK 与时钟拉伸。",
                  "stc89": "STC89 用软件 I2C 驱动 OLED/AT24C02，P1 口先写 1 再读；上拉 4.7k；下载串口 P3.0/P3.1 与 I2C 引脚分开规划。",
                  "stc15": "STC15 优先软件 I2C 并注意 1T 模式延时；若具体型号带硬件 I2C，按手册配置 SFR 与 P_SW 重映射，上拉 4.7k。",
                  "stc8": "STC8H 硬件 I2C 需配置 I2CCFG 主机使能/速率与 I2CMSCR 命令序列，轮询 I2CMSST 状态并清标志；SDA/SCL 用 P_SW2/P_SW3 映射，外部 4.7k 上拉。"}[key],
                 _add_cmds(key, {"classic51": "AT89S51 ISP 下载（SPI）或通用编程器", "stc89": "stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex", "stc15": "stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex", "stc8": "stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex"}[key])),
        "spi": B(spi_inst, pins_spi, spi_regs, spi_apis, spi_errs,
                 {"classic51": "经典 51 无硬件 SPI，软件 SPI 通过 P1/P3 位操作，注意移位顺序与 CS 时序；AT89S51 ISP 使用独立 SPI 编程口。",
                  "stc89": "STC89 无硬件 SPI，SPI 屏/Flash 通过软件 SPI 位操作；注意 5V/3.3V 电平与 P1/P2 上拉。",
                  "stc15": "STC15 硬件 SPI 由 SPCTL 使能主机/位数/极性，写 SPDAT 后查 SPSTAT 标志；引脚由 P_SW 重映射到排针。",
                  "stc8": "STC8H 硬件 SPI 由 SPCTL 配置主机/时钟/极性，写 SPDAT 并清 SPSTAT；引脚经 P_SW2/P_SW3 重映射，注意与下载口复用。"}[key],
                 _add_cmds(key, "sdcc -mmcs51 --model-large -o firmware.ihx main.c", "stcgal -P " + ({"classic51": "stc89", "stc89": "stc89", "stc15": "stc15", "stc8": "stc8"}[key]) + " -p /dev/ttyUSB0 firmware.hex")),
        "uart": B(uart_inst, pins_uart, uart_regs, ["uart_init()", "uart_send()", "uart_isr() __interrupt(4)", "TI/RI 轮询或中断清标志", "SCON/SBUF 读写", "sdcc/Keil 编译与 STC-ISP 下载"], uart_errs,
                  {"classic51": "经典 51 串口用 Timer1 方式 1/2 产生波特率，常用 11.0592 MHz + TH1=0xFD@9600；中断中清 TI/RI。",
                   "stc89": "STC89 串口兼作 STC-ISP 下载口：P3.0/P3.1 接 USB-TTL 需交叉并共地，冷启动下载；6T/12T 模式影响定时初值。",
                   "stc15": "STC15 为 1T 内核，波特率发生器与 12T 计算不同；多串口需分别配置 S2CON/S3CON/S4CON 与 P_SW 引脚切换。",
                   "stc8": "STC8H 多串口使用时逐个配置 S2CON/S3CON/S4CON 与定时器；UART1 的 P3.0/P3.1 兼 USB 下载，注意下载与通信模式切换。"}[key],
                  _add_cmds(key, {"classic51": "s51 -t 8051 firmware.ihx", "stc89": "stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex", "stc15": "stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex", "stc8": "stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex"}[key])),
        "can": B(can_inst, pins_can, MCP_REGS if key != "stc8" else MCP_REGS, ["软件/硬件 SPI 读写 MCP2515", "mcp2515_reset()（自写驱动）", "mcp2515_set_bitrate()（自写驱动）", "mcp2515_send_message()（自写驱动）", "mcp2515_read_status()（自写驱动）"],
                 can_errs,
                 {"classic51": "经典 51 无内置 CAN：通过软件 SPI（P1/P3 位操作）驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断；总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算。",
                      "stc89": "STC89 无内置 CAN：通过软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断；总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算。",
                      "stc15": "STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断；总线两端 120Ω、共地。",
                      "stc8": "STC8H 无内置 CAN 标配：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断；总线两端 120Ω、共地。"}[key],
                 _add_cmds(key, "sdcc -mmcs51 --model-large -o firmware.ihx main.c", "stcgal -P " + ({"classic51": "stc89", "stc89": "stc89", "stc15": "stc15", "stc8": "stc8"}[key]) + " -p /dev/ttyUSB0 firmware.hex")),
    }


for _k in ("classic51", "stc89", "stc15", "stc8", "mcs51-toolchain"):
    BUS[_k] = _mcs51_bus(_k)

# ===================================================================== MSP430
def _msp_bus(key):
    if key == "msp430-tools":
        return {
            "i2c": B("工具链不绑定单一 USCI：G2 为 USCI_B I2C；F5xx/F6xx/FR59 为 eUSCI_B I2C",
                     ["P1.6 SCL / P1.7 SDA（MSP430G2553 USCI_B0 示例）", "P3.0/P3.1 或 P3.5/P3.4（F5529 USCI_B0，按 DS）", "FR5969 USCI_B0 按 LaunchPad 排针"],
                     ["G2：UCB0CTL0/CTL1/I2CSA/I2COA/STAT/TXBUF/RXBUF", "F5xx/FR59：UCB0CTLW0/CTLW1/I2CSA/I2COA0/STATW/TXBUF/RXBUF"],
                     ["msp430-gcc -mmcu=...", "mspdebug tilib/rf2500", "DriverLib USCI_B_I2C_initMaster()", "Energia Wire.begin()", "msp430-objdump 查寄存器"],
                     ["mspdebug: Could not find device（SBW 接线/跳线/USB 权限）", "I2C NACK（USCI_B 地址/上拉/引脚复用错）", "G2 与 F5xx 寄存器模型混用（USCI vs eUSCI）", "低功耗下 ACLK/SMCLK 停止导致 I2C 时序异常"],
                     "MSP430 工具链按目标选择 GCC/mspdebug/CCS；I2C 开发先确认目标 USCI/eUSCI 寄存器与引脚，再烧录扫描固件并用逻辑分析仪核对 ACK。",
                     _add_cmds(key, "mspdebug tilib 'prog firmware.elf'", "msp430-objcopy -O ihex firmware.elf firmware.hex")),
            "spi": B("工具链不绑定单一 SPI：USCI_A0/B0（G2）或 eUSCI_A0/B0（F5xx/FR59）",
                     ["USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例）", "USCI_A0/A1/B0/B1 引脚按 F5529/F6xx/FR59 DS"],
                     ["G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1", "F5xx/FR59：UCA0CTLW0/BRW/MCTLW、UCB0CTLW0/BRW"],
                     ["msp430-gcc -mmcu=...", "mspdebug tilib 'prog firmware.elf'", "DriverLib USCI_B_SPI_initMaster()", "Energia SPI.begin()", "SPI.transfer()"],
                     ["mspdebug 烧录失败（SBW 接线/供电）", "SPI 时钟/极性配置与从机模式不匹配", "USCI/eUSCI 寄存器混用导致配置无效", "CS 未控制/引脚未设 PxSEL 导致无波形"],
                     "工具链验证 SPI 时先烧录最小回环/读 ID 固件，再用逻辑分析仪看 SCK/MOSI/CS；注意 G2 与 F5xx 的 USCI/eUSCI 寄存器命名不同。",
                     _add_cmds(key, "mspdebug rf2500 'prog firmware.elf'", "msp430-size firmware.elf")),
            "uart": B("工具链使用 BSL UART 引导与 LaunchPad 虚拟串口；目标 UART 为 USCI_A/eUSCI_A",
                      ["BSL UART TX/RX（按 SLAU319 与目标型号引脚）", "G2 LaunchPad：P1.1 RXD / P1.2 TXD（UCA0）", "F5529 LaunchPad：UART 经 USB 背板（UCA0）"],
                      ["G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF", "F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF"],
                      ["msp430-gcc -mmcu=...", "mspdebug tilib gdb", "BSL 串口升级工具（按 SLAU319）", "Energia Serial.begin()", "picocom -b 9600/115200"],
                      ["mspdebug 连接失败（SBW 接线/jumper）", "BSL 升级失败（进入序列/TX-RX/波特率）", "UART 乱码（时钟源/BRW/MCTLW 配置错）", "LPM 唤醒后时钟未恢复导致波特率异常"],
                      "MSP430 UART 需先配置时钟（ACLK/SMCLK）再算 BRW/调制位；BSL 升级注意进入序列与电平；LaunchPad 虚拟串口跳线帽要接通对应 TX/RX。",
                      _add_cmds(key, "mspdebug tilib 'prog firmware.elf'", "mspdebug rf2500 'prog firmware.elf'")),
            "can": B("MSP430 无内置 CAN 标配：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器",
                     ["USCI/eUSCI SPI 引脚外接 MCP2515（CS/INT 接 GPIO）", "按 LaunchPad 排针与目标 DS 选 SPI 引脚"],
                     MCP_REGS, ["SPI 读写 MCP2515", "mcp2515_reset()（自写驱动）", "mcp2515_set_bitrate()（自写驱动）", "mcp2515_send_message()（自写驱动）"],
                     ["MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振）", "CANINTF.TX0IF/RX0IF 未清导致重复中断", "EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）", "mspdebug 烧录成功但 SPI 引脚复用/PxSEL 未配"],
                     "工具链验证 CAN 时先确认 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V 收发器，再用 CAN 分析仪确认 500 kbit/s；两端 120Ω 终端。",
                     _add_cmds(key, "msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c", "mspdebug tilib 'prog firmware.elf'")),
        }
    is_g2 = key == "msp430g2"
    regs_i2c = (["UCB0CTL0", "UCB0CTL1", "UCB0I2CSA", "UCB0I2COA", "UCB0STAT", "UCB0TXBUF", "UCB0RXBUF", "UCB0I2CIE"]
                if is_g2 else
                ["UCB0CTLW0", "UCB0CTLW1", "UCB0I2CSA", "UCB0I2COA0", "UCB0STATW", "UCB0TBCNT", "UCB0TXBUF", "UCB0RXBUF"])
    regs_spi = (["UCA0CTL0", "UCA0CTL1", "UCA0BR0", "UCA0BR1", "UCA0TXBUF", "UCA0RXBUF", "UCB0CTL0", "UCB0CTL1"]
                if is_g2 else
                ["UCA0CTLW0", "UCA0BRW", "UCA0MCTLW", "UCA0TXBUF", "UCA0RXBUF", "UCB0CTLW0", "UCB0BRW"])
    regs_uart = (["UCA0CTL0", "UCA0CTL1", "UCA0BR0", "UCA0BR1", "UCA0MCTL", "UCA0TXBUF", "UCA0RXBUF"]
                 if is_g2 else
                 ["UCA0CTLW0", "UCA0BRW", "UCA0MCTLW", "UCA0TXBUF", "UCA0RXBUF", "UCA0STATW", "UCA0IE"])
    if key == "msp430g2":
        i2c_inst = "USCI_B0（I2C 主机/从机，需外部上拉）"
        spi_inst = "USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）"
        uart_inst = "USCI_A0（UART/SPI，P1.1 RXD / P1.2 TXD 或 P1.4/P1.5）"
        pins_i2c = ["P1.6 SCL / P1.7 SDA（UCB0 I2C，需 4.7k 上拉）"]
        pins_spi = ["P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例）", "P1.4/P1.5 复用 UCA0 引脚"]
        pins_uart = ["P1.1 RXD / P1.2 TXD（UCA0 UART 模式）", "P1.4/P1.5 复用 UCA0 RXD/TXD（按 UCA0CTL1/UCA0CTL0）"]
        pins_can = ["USCI_A0/B0 SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器"]
        i2c_apis = ["USCI_B_I2C_initMaster()", "USCI_B_I2C_setSlaveAddress()", "USCI_B_I2C_masterSendSingleByte()", "USCI_B_I2C_masterReceiveSingleByte()", "USCI_B_I2C_enable()", "Wire.begin()（Energia）"]
        spi_apis = ["USCI_B_SPI_initMaster()", "USCI_B_SPI_transmitData()", "USCI_B_SPI_receiveData()", "USCI_A_SPI_transmitData()", "SPI.begin()", "SPI.transfer()"]
        uart_apis = ["USCI_A_UART_init()", "USCI_A_UART_transmitData()", "USCI_A_UART_receiveData()", "USCI_A_UART_enable()", "Serial.begin()", "Serial.write()"]
        i2c_errs = ["UCB0 I2C NACK（从机地址/上拉/引脚复用错）", "UCB0STAT 标志未清导致总线忙", "SDA 被拉低总线死锁（发 9 个 SCL 恢复）", "PxSEL 未设为 USCI 功能导致无波形"]
        spi_errs = ["SPI 时钟/极性/相位与从机不匹配", "UCB0/UCA0 中断标志未清导致传输阻塞", "CS 未由 GPIO 控制/未拉低", "USCI 模块未使能（UCTL1.USCI 未置位）"]
        uart_errs = ["UCA0 UART 波特率不准（SMCLK/ACLK 时钟源与 BR0/BR1/MCTL 配置错）", "TX/RX 未交叉/未共地导致无日志", "UCA0RXIFG/UCTXIFG 未清导致中断异常", "LPM 唤醒后时钟未恢复导致波特率异常"]
        i2c_note = "USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位；P1.6/P1.7 设为外设功能并外接 4.7k 上拉；SCL 时钟由 SMCLK/ACLK 与分频决定。"
        spi_note = "USCI SPI 需配置 UCA0CTL0 的 CKPL/CKPH/MSB 与 UCA0CTL1 时钟源；UCA0CLK 输出给从机时注意 3.3V 电平；CS 用普通 GPIO 软件控制。"
        uart_note = "USCI_A0 支持 UART/SPI 两种模式，切换需重新配置 UCA0CTL0/CTL1；波特率由 BR0/BR1 与调制位 UCA0MCTL 决定，低功耗时 ACLK 精度影响波特率。"
    else:
        tabs = {
            "msp430f5529": dict(i2c="USCI_B0/USCI_B1（eUSCI I2C）", spi="USCI_A0/A1、USCI_B0/B1（eUSCI SPI）", uart="USCI_A0/A1（UART，UCA0 经 USB 背板）",
                                i2c_pins=["P3.0 SCL / P3.1 SDA（UCB0 I2C，按 F5529 DS）", "P3.5/P3.4 或 P4 端口映射可选（按 DS/LaunchPad）"],
                                spi_pins=["P3.0–P3.3（UCB0/UCA0 SPI 组，SCK/MOSI/MISO/CS 按 DS）", "P5.0–P5.3（UCB1/UCA1 SPI 组，按封装）"],
                                uart_pins=["P3.3 TX / P3.4 RX（UCA0，接 USB 背板调试）", "P4.4 RXD / P4.5 TXD（UCA0 可选引脚，按 DS）"],
                                can_pins=["P3/P5 USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器"]),
            "msp430f5525": dict(i2c="USCI_B0/USCI_B1（eUSCI I2C，按 64-pin 封装）", spi="USCI_A0/A1、USCI_B0/B1（eUSCI SPI）", uart="USCI_A0/A1（UART）",
                                i2c_pins=["P3.0 SCL / P3.1 SDA（UCB0，按 F5525 64-pin DS）", "P3.5/P3.4（按具体引脚表）"],
                                spi_pins=["P3.0–P3.3（USCI_A0/B0 SPI，按 F5525 DS）"],
                                uart_pins=["P3.3 TX / P3.4 RX（UCA0 UART，按 F5525 DS）", "P4.x 端口映射备用（PMAP）"],
                                can_pins=["P3/P5 USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器"]),
            "msp430f6xx": dict(i2c="USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）", spi="USCI_A0/A1/A2、USCI_B0/B1（eUSCI SPI，按型号）", uart="USCI_A0/A1/A2（UART，按型号）",
                               i2c_pins=["P3.0 SCL / P3.1 SDA（UCB0，按 F673x/F672x DS）", "P3.5/P3.4（按封装与引脚表）"],
                               spi_pins=["P3.0–P3.3（USCI_A0/B0 SPI）", "P5/P8 复用 USCI 引脚（按型号）"],
                               uart_pins=["P3.3 TX / P3.4 RX（UCA0 UART）", "P2/P4 复用 UART 引脚（按型号）"],
                               can_pins=["USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器"]),
            "msp430fr59": dict(i2c="USCI_B0（eUSCI I2C）", spi="USCI_A0/A1、USCI_B0（eUSCI SPI）", uart="USCI_A0/A1（UART）",
                               i2c_pins=["P1.6 SCL / P1.7 SDA（UCB0 I2C，按 FR5969 DS/LaunchPad）", "P2.x 可经端口映射（按 DS）"],
                               spi_pins=["P1.5 CLK / P1.6 SIMO / P1.7 SOMI（UCB0 SPI 示例）", "P2.0–P2.2（UCA0 SPI，按 DS）"],
                               uart_pins=["P2.0 TX / P2.1 RX（UCA0 UART，按 FR5969 DS/LaunchPad）", "P1.2/P1.3（UCA1 或 UCA0 备用，按 DS）"],
                               can_pins=["USCI_B0/A0 SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器"]),
        }[key]
        i2c_inst, spi_inst, uart_inst = tabs["i2c"], tabs["spi"], tabs["uart"]
        pins_i2c, pins_spi, pins_uart, pins_can = tabs["i2c_pins"], tabs["spi_pins"], tabs["uart_pins"], tabs["can_pins"]
        i2c_apis = ["USCI_B_I2C_initMaster()", "USCI_B_I2C_setSlaveAddress()", "USCI_B_I2C_masterSendSingleByte()", "USCI_B_I2C_masterReceiveSingleByte()", "USCI_B_I2C_enable()", "eUSCI_B 寄存器操作"]
        spi_apis = ["USCI_B_SPI_initMaster()", "USCI_B_SPI_transmitData()", "USCI_B_SPI_receiveData()", "USCI_A_SPI_transmitData()", "eUSCI_A/B 寄存器操作", "SPI.transfer()"]
        uart_apis = ["USCI_A_UART_init()", "USCI_A_UART_transmitData()", "USCI_A_UART_receiveData()", "USCI_A_UART_enable()", "eUSCI_A 寄存器操作", "Serial.write()"]
        i2c_errs = ["UCB0 I2C NACK（从机地址/上拉/引脚复用错）", "eUSCI_B 中断/状态标志未清导致总线忙", "SDA 被拉低总线死锁（发 9 个 SCL 恢复）", "PxSEL0/PxSEL1 未设为 USCI 功能导致无波形"]
        spi_errs = ["eUSCI SPI 时钟/极性/相位与从机不匹配", "eUSCI 中断标志未清导致传输阻塞", "CS 未由 GPIO 控制/未拉低", "eUSCI 模块未使能（CTLW0 配置顺序错）"]
        uart_errs = ["eUSCI UART 波特率不准（BRW/MCTLW 与时钟源配置错）", "TX/RX 未交叉/未共地导致无日志", "UCA0RXIFG/UCTXIFG 未清导致中断异常", "LPM 唤醒后时钟未恢复导致波特率异常"]
        i2c_note = "eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST；SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉。"
        spi_note = "eUSCI SPI 需配置 CTLW0（时钟源/极性/相位/MSB）、BRW 波特率与 UCA0CTLW0 主从模式；CS 用 GPIO 控制；注意 eUSCI_A 与 eUSCI_B 寄存器宽度/别名差异。"
        uart_note = "eUSCI_A UART 配置顺序：SWRST=1 → CTLW0 时钟源/字符长度/停止位/校验 → BRW 与 MCTLW 调制 → 清 SWRST → 使能 UCA0IE；注意波特率误差与低功耗时钟源。"
    if key == "msp430fr59":
        i2c_note += " FR59xx 采用 FRAM，寄存器/引脚以 FR59xx 数据手册与 LaunchPad 排针为准。"
    return {
        "i2c": B(i2c_inst, _extract_pins(key, r"I2C|SDA|SCL|USCI|UCB", pins_i2c), regs_i2c, i2c_apis, i2c_errs, i2c_note,
                 _add_cmds(key, "mspdebug tilib 'prog firmware.elf'", "msp430-size firmware.elf")),
        "spi": B(spi_inst, _extract_pins(key, r"SPI|SCK|MOSI|MISO|SIMO|SOMI|USCI|UCA", pins_spi), regs_spi, spi_apis, spi_errs, spi_note,
                 _add_cmds(key, "mspdebug tilib 'prog firmware.elf'", "msp430-objdump -d firmware.elf")),
        "uart": B(uart_inst, _extract_pins(key, r"UART|TX|RX|串口|USCI|UCA", pins_uart), regs_uart, uart_apis, uart_errs, uart_note,
                 _add_cmds(key, "mspdebug tilib 'prog firmware.elf'", "msp430-size firmware.elf")),
        "can": B("无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器", _extract_pins(key, r"SPI|USCI|引脚", pins_can),
                 MCP_REGS, ["SPI 读写 MCP2515", "mcp2515_reset()（自写驱动）", "mcp2515_set_bitrate()（自写驱动）", "mcp2515_send_message()（自写驱动）"],
                 ["MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振）", "CANINTF.TX0IF/RX0IF 未清导致重复中断", "EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）", "PxSEL0/PxSEL1 未配 SPI 引脚导致无波形"],
                 "外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地。",
                 _add_cmds(key, "mspdebug tilib 'prog firmware.elf'", "msp430-size firmware.elf")),
    }


for _k in ("msp430g2", "msp430f5529", "msp430f5525", "msp430f6xx", "msp430fr59", "msp430-tools"):
    BUS[_k] = _msp_bus(_k)

# ===================================================================== Linux SBC
def _linux_bus(key):
    if key == "linux-tools":
        return {
            "i2c": B("Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）",
                     ["/dev/i2c-N（i2cdetect -l 查总线号）", "DT：&i2cX { status = \"okay\"; clock-frequency = <100000>; }"],
                     ["i2c-dev", "i2c-core", "i2c-tools", "DT i2c 节点", "pinctrl i2c 复用"],
                     ["i2c_transfer()（内核）", "ioctl(I2C_RDWR)（用户态）", "libi2c：i2c_smbus_read_byte()", "i2cdetect/i2cget/i2cset/i2ctransfer", "dtoverlay/DT overlay"],
                     ["i2cdetect: command not found（安装 i2c-tools）", "Permission denied（/dev/i2c-N 权限/i2c 组）", "Remote I/O error / EREMOTEIO（NACK/地址错/上拉缺失）", "总线无节点（DT 未启用或 pinmux 被占用）", "i2c timeout（SCL 被从机拉低/总线死锁）"],
                     "Linux 用户态用 i2c-tools 扫总线：i2cdetect -y N 前确认 DT 已启用该 i2c 节点且 pinctrl 正确；i2cget/i2cset 仅适合调试，量产用内核驱动或 i2c-dev + 超时控制；上拉电阻按总线电容计算。",
                     _add_cmds(key, "i2cdetect -l", "i2cdetect -y 1", "i2cget -y 1 0x3c 0x00", "i2cset -y 1 0x3c 0x00 0xAE")),
            "spi": B("Linux spidev/spi-core 子系统（/dev/spidevX.Y，由 DT 启用）",
                     ["/dev/spidevX.Y（ls /sys/class/spidev/）", "DT：&spiX { status = \"okay\"; spidev@0 { compatible = \"spidev\"; reg = <0>; }; }"],
                     ["spidev", "spi-core", "spi_master", "DT spi 节点", "pinctrl spi 复用"],
                     ["ioctl(SPI_IOC_MESSAGE)（spidev）", "spi_sync()（内核）", "spi_setup()", "spidev_test", "dtoverlay/DT overlay"],
                     ["spidev_test: can't open device /dev/spidev0.0（DT 未启用/节点不存在）", "SPI_IOC_MESSAGE: Invalid argument（模式/位宽/速度参数错）", "读到 0x00/0xFF（CS/时钟/模式或接线错）", "SPI 传输超时/数据错位（DMA/片选时序/走线过长）", "spidev 节点权限不足或 spidev 被内核驱动占用"],
                     "Linux SPI 先确认 /dev/spidevX.Y 与 DT 节点，再用 spidev_test 验证 CPOL/CPHA/速率；CS 可由 spidev 控制或 GPIO 手动；不要与其他驱动共用同一 CS/SPI 主机。",
                     _add_cmds(key, "ls /sys/class/spidev/", "spidev_test -D /dev/spidev0.0 -s 1000000", "spidev_test -D /dev/spidev0.0 -H -s 1000000")),
            "uart": B("Linux serial/tty 子系统（/dev/ttyS*、/dev/ttyAMA*、/dev/ttyUSB*）",
                      ["/dev/ttyS0 或 /dev/ttyAMA0（调试串口，按板级 DT/alias）", "/dev/ttyUSB0（USB-UART 适配器）"],
                      ["serial_core", "tty/serial 驱动", "termios（波特率/校验/流控）", "DT aliases/serial 节点", "RS485 属性 linux,rs485-enabled-at-boot-time"],
                      ["open()/tcsetattr()/read()/write()", "stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb", "termios cfsetispeed/cfsetospeed", "ioctl(TIOCSRS485)", "minicom/picocom/screen"],
                      ["stty: /dev/ttyS0: No such device or address（DT 未启用/设备名错）", "Permission denied（tty 组/udev 权限）", "串口乱码（波特率/时钟/地线问题）", "RS485 收发方向未切换导致回显/丢包", "console 占用导致登录提示与业务串口冲突"],
                      "Linux 串口调试先用 stty 配置 115200 8N1 并关闭流控；用于业务前确认不被 console/getty 占用；RS485 用 DT 属性或 ioctl 控制方向；USB-UART 用 udev 固定设备名。",
                      _add_cmds(key, "stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb -crtscts", "picocom -b 115200 /dev/ttyS0", "sudo systemctl stop serial-getty@ttyS0.service")),
            "can": B("Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）",
                     ["can0（ip link show 查状态）", "DT：&can0 { status = \"okay\"; }; 或 SPI MCP2515 overlay 定义 can0"],
                     ["netdev/can", "can_raw", "can_bcm", "DT can 节点", "MCP2515 spi-can 驱动"],
                     ["socket(PF_CAN, SOCK_RAW, CAN_RAW)", "bind()/sendto()/recvfrom()", "ip link set can0 up type can bitrate 500000", "candump/cansend/cangen/canplayer", "ip -details -statistics link show can0"],
                     ["RTNETLINK answers: Device or resource busy（can0 已 up/被占用）", "ip link set can0 up 失败（DT/驱动/收发器/时钟未就绪）", "bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK）", "candump 无数据（filter/接口未 up/接线 TX/RX 反）", "MCP2515 中断未触发（overlay interrupt GPIO 错）"],
                     "SocketCAN 先 ip link set can0 type can bitrate 500000 并 up，再用 candump/cansend 验证；两端 120Ω 终端、共地；CAN FD 需 dbitrate 与 mtu 配置；MCP2515 需 8 MHz 晶振 overlay。",
                     _add_cmds(key, "ip link show can0", "sudo ip link set can0 up type can bitrate 500000", "candump can0", "cansend can0 123#DEADBEEF", "ip -details -statistics link show can0")),
        }
    if key == "rpi":
        i2c_inst = "I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）"
        spi_inst = "SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）"
        uart_inst = "UART0（GPIO14/15，40-pin 8/10，需启用）；Pi 4/5 另有 UART2–5 可映射"
        can_inst = "无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）"
        pins_i2c = ["物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉）", "GPIO0/1（ID EEPROM I2C0，勿作普通总线）"]
        pins_spi = ["物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）"]
        pins_uart = ["物理 8/10：GPIO14 TXD / GPIO15 RXD（UART0，需在 config.txt 启用）", "物理 32/33：GPIO12/GPIO13（UART4/PWM，按型号复用）"]
        pins_can = ["SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置）"]
        i2c_cmds = ["i2cdetect -y 1", "i2cget -y 1 0x3c 0x00", "i2cset -y 1 0x3c 0x00 0xAE", "dtparam=i2c_arm=on（/boot/firmware/config.txt）", "ls /dev/i2c-*"]
        spi_cmds = ["spidev_test -D /dev/spidev0.0 -s 1000000", "dtparam=spi=on（/boot/firmware/config.txt）", "ls /sys/class/spidev/", "spidev_test -D /dev/spidev0.0 -H -s 1000000"]
        uart_cmds = ["enable_uart=1（/boot/firmware/config.txt）", "stty -F /dev/ttyAMA0 115200 cs8 -cstopb -parenb", "minicom -D /dev/ttyAMA0 -b 115200", "ls /dev/ttyAMA* /dev/ttyS*", "dmesg | grep -i tty"]
        can_cmds = ["dtoverlay=mcp2515-can0,oscillator=16000000,interrupt=25（/boot/firmware/config.txt）", "ip link show can0", "sudo ip link set can0 up type can bitrate 500000", "candump can0", "cansend can0 123#DEADBEEF"]
        notes = {
            "i2c": "树莓派 40-pin 的 GPIO2/3 已焊 1.8k 上拉，长线/多从机仍按总线电容核算；启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同。",
            "spi": "SPI0 的 CE0/CE1 由 spidev 自动控制；SPI1 需 dtoverlay=spi1-* 启用；MCP2515/显示屏等外设 3.3V 电平，5V 模块需电平转换。",
            "uart": "UART0 默认可能被蓝牙/console 占用，需在 config.txt 关闭 console 或启用 mini UART 并核对 /dev/ttyAMA0 与 /dev/ttyS0 对应关系；TX/RX 交叉并共地。",
            "can": "树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0；必须外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK。",
        }
        errs = {
            "i2c": ["i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）", "i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）", "总线被设备树/其他驱动占用（/dev/i2c-1 busy）", "GPIO2/3 被配置为普通 GPIO 或 HAT ID EEPROM 冲突"],
            "spi": ["spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）", "SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）", "SPI 频率过高导致数据错位/CRC 失败", "SPI1 未启用或引脚被蓝牙/其他功能占用"],
            "uart": ["/dev/ttyAMA0 无输出（enable_uart=1 未设或 console 占用）", "串口乱码（波特率/时钟源或 TX/RX 接反/未共地）", "Permission denied（未加入 dialout 组）", "蓝牙占用 PL011 导致 mini UART 时钟不稳定"],
            "can": ["can0 不存在（mcp2515 overlay 未生效或晶振参数错）", "ip link set can0 up 失败（收发器/中断引脚/SPI 配置错）", "candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）", "MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文"],
        }
    elif key == "rockchip":
        i2c_inst = "I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用"
        spi_inst = "SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）"
        uart_inst = "UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）"
        can_inst = "CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）"
        pins_i2c = ["i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT", "常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准）"]
        pins_spi = ["spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT", "SPI NOR Flash 占用引脚不得外接"]
        pins_uart = ["UART2 调试串口（通常 1500000 8N1，按板级 dts）", "UART TX/RX 按板级排针与 pinmux 表"]
        pins_can = ["CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平", "CAN1（按 RK3568/RK3588 型号与板级引出）"]
        i2c_cmds = ["i2cdetect -l", "i2cdetect -y 4", "i2cget -y 4 0x3c 0x00", "cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins", "dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts"]
        spi_cmds = ["ls /sys/class/spidev/", "spidev_test -D /dev/spidev0.0 -s 1000000", "cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins", "fdtdump /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb | grep -i spi", "dmesg | grep -i spi"]
        uart_cmds = ["stty -F /dev/ttyS2 1500000 cs8 -cstopb -parenb", "minicom -D /dev/ttyS2 -b 1500000", "ls /dev/ttyS*", "dmesg | grep -i tty", "cat /proc/cmdline"]
        can_cmds = ["ip link show can0", "sudo ip link set can0 up type can bitrate 500000", "candump can0", "cansend can0 123#DEADBEEF", "ip -details -statistics link show can0"]
        notes = {
            "i2c": "RK3568/RK3588 的 I2C 引脚经 pinctrl 复用，DT 中需同时启用 i2cX 节点并配置 pinctrl；用户态用 i2c-dev，先 i2cdetect -l 查实际总线号，禁止照搬其他平台总线号。",
            "spi": "SPI 需在 DT 启用 spiX 节点并挂 spidev/设备驱动，pinctrl 复用正确；注意部分 SPI NOR Flash 启动介质占用，外设勿冲突；BSP 与 mainline 的 DT 节点/引脚可能不同。",
            "uart": "RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用；TX/RX 交叉、3.3V 电平，长线加保护。",
            "can": "RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl；SocketCAN 用 ip link 设 bitrate 后 up；无收发器时 TX/RX 逻辑信号不可直连差分总线。",
        }
        errs = {
            "i2c": ["i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突）", "Remote I/O error/NACK（从机地址错/上拉缺失/未供电）", "i2c timeout（SCL 被拉低或从机挂死）", "i2cdetect Permission denied（用户组/udev 权限）"],
            "spi": ["/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）", "SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）", "SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）", "mainline 与 BSP 设备树 SPI 节点命名/引脚不一致"],
            "uart": ["/dev/ttyS2 不存在（DT uart 节点未启用或编号不同）", "串口乱码（波特率不匹配/时钟源或地线问题）", "console 占用导致登录/业务冲突", "Permission denied（tty 组权限）"],
            "can": ["can0 不存在（DT can 节点未启用或驱动缺失）", "ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）", "bus-off/error-passive（终端缺失、无节点 ACK、位定时错）", "candump 无数据（TX/RX 接反或未接共地/终端）"],
        }
    elif key == "allwinner":
        i2c_inst = "TWI/I2C 控制器（H3/H6/A64 常见 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用"
        spi_inst = "SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；部分用于 SPI NOR 启动）"
        uart_inst = "UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0"
        can_inst = "D1/T113 等部分型号带 CAN 控制器；H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 确认）"
        pins_i2c = ["TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT", "如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准）"]
        pins_spi = ["SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT", "SPI NOR 启动占用引脚不得外接"]
        pins_uart = ["UART0 调试串口（ttyS0，115200 8N1，按板级 dts）", "UART TX/RX 按板级排针与 pinctrl"]
        pins_can = ["D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器", "H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器"]
        i2c_cmds = ["i2cdetect -l", "i2cdetect -y 0", "i2cget -y 0 0x3c 0x00", "cat /sys/kernel/debug/pinctrl/*/pinmux-pins", "dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts"]
        spi_cmds = ["ls /sys/class/spidev/", "spidev_test -D /dev/spidev0.0 -s 1000000", "cat /sys/kernel/debug/pinctrl/*/pinmux-pins", "dmesg | grep -i spi", "fdtdump /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb | grep -i spi"]
        uart_cmds = ["stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb", "minicom -D /dev/ttyS0 -b 115200", "ls /dev/ttyS*", "dmesg | grep -i tty", "cat /proc/cmdline"]
        can_cmds = ["ip link show can0", "sudo ip link set can0 up type can bitrate 500000", "candump can0", "cansend can0 123#DEADBEEF", "ip -details -statistics link show can0"]
        notes = {
            "i2c": "全志平台用 pinctrl-sunxi + DT 启用 TWI/I2C 节点，总线号以 i2cdetect -l 为准；H3/H6/A64 与 D1 的引脚复用表不同，移植时按具体 SoC User Manual 核对 SDA/SCL。",
            "spi": "SPI 需在 DT 启用 spiX 并配 pinctrl，部分板卡 SPI0 用于 SPI NOR 启动；spidev 节点需显式添加；D1 与 H3/H6/A64 的 SPI 控制器/引脚不同。",
            "uart": "全志调试串口通常为 UART0/ttyS0 115200 8N1；业务串口需在 DT 启用并解除 console 占用；TX/RX 交叉、3.3V 电平；D1 寄存器/引脚按 D1 User Manual。",
            "can": "H3/H6/A64 通常无内置 CAN，使用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器；D1 等带 CAN 型号按 DT 启用 canX 并外接收发器；两端 120Ω 终端。",
        }
        errs = {
            "i2c": ["i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）", "Remote I/O error/NACK（地址/上拉/供电错）", "i2c timeout（SCL 被拉低/从机挂死）", "D1 套用 H3/H6 引脚复用导致无波形"],
            "spi": ["/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）", "SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）", "SPI 与 SPI NOR 启动引脚冲突", "主线与 BSP 设备树引脚/节点不一致"],
            "uart": ["/dev/ttyS0 无输出（DT uart 节点未启用或 console 配置错）", "串口乱码（波特率/时钟或 TX/RX 接反/未共地）", "Permission denied（tty 组权限）", "D1 串口编号/引脚与 H3/H6/A64 不同"],
            "can": ["can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）", "ip link set can0 up 失败（收发器/时钟/pinctrl 错）", "bus-off/error-passive（终端缺失/无 ACK/位定时错）", "MCP2515 SPI/INT 引脚与板级 DT 不符"],
        }
    else:  # other-sbc
        i2c_inst = "按板卡：BeagleBone I2C1/I2C2；Jetson I2C0–I2C8；Orange Pi/NanoPi/LicheeRV 按 SoC/DT（均通过 i2c-dev）"
        spi_inst = "按板卡：BeagleBone SPI0/SPI1；Jetson SPI0/SPI1；Orange Pi/NanoPi/LicheeRV 按 SoC/DT"
        uart_inst = "按板卡：BeagleBone UART0–UART5；Jetson UART（调试串口 ttyTHS*/ttyS*）；Orange Pi/NanoPi/LicheeRV 按 DT"
        can_inst = "BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；LicheeRV D1 按型号带 CAN"
        pins_i2c = ["BeagleBone P9 排针 I2C1/I2C2（P9.17/18/19/20 等，按 SRM）", "Jetson 40-pin I2C（GPIO 对应引脚按载板 pinmux）", "OrangePi/NanoPi/LicheeRV 40-pin I2C（按板级原理图与 DT）"]
        pins_spi = ["BeagleBone P9 排针 SPI0/SPI1（按 SRM 与 config-pin）", "Jetson 40-pin SPI0/SPI1（jetson-io.py 配置 pinmux）", "OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT）"]
        pins_uart = ["BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*）", "Jetson 调试串口与 40-pin UART（按 JetPack pinmux）", "OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT）"]
        pins_can = ["BeagleBone P9 SPI + config-pin 外接 MCP2515 cape/模块", "Jetson 40-pin SPI + MCP2515 或 USB-CAN", "LicheeRV D1 CAN 排针（按板级 DT）+ 收发器"]
        i2c_cmds = ["i2cdetect -l", "i2cdetect -y 1", "i2cget -y 1 0x3c 0x00", "dtc -I fs -O dts /proc/device-tree > board.dts", "dmesg | grep -i i2c"]
        spi_cmds = ["ls /sys/class/spidev/", "spidev_test -D /dev/spidev0.0 -s 1000000", "config-pin -q P9.17（BeagleBone，按 SRM）", "sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）", "dmesg | grep -i spi"]
        uart_cmds = ["stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb", "minicom -D /dev/ttyS0 -b 115200", "ls /dev/ttyS* /dev/ttyTHS* /dev/ttyO*", "dmesg | grep -i tty", "cat /proc/cmdline"]
        can_cmds = ["ip link show can0", "sudo ip link set can0 up type can bitrate 500000", "candump can0", "cansend can0 123#DEADBEEF", "ip -details -statistics link show can0"]
        notes = {
            "i2c": "BeagleBone/Jetson/OrangePi 等板卡的 40-pin/46-pin 引脚编号与 SoC GPIO 编号不同，必须按板级 SRM/原理图/DT 核对；Jetson 用 jetson-io.py，BeagleBone 用 config-pin/SRM，勿套用其他平台引脚编号。",
            "spi": "BeagleBone SPI 需 config-pin 或 cape overlay；Jetson 需 jetson-io.py 启用 SPI pinmux；OrangePi/NanoPi/LicheeRV 按 DT 启用 spidev 与 pinctrl；3.3V 电平，注意板级复用冲突。",
            "uart": "各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases；避免 console 占用业务串口；TX/RX 交叉共地。",
            "can": "BeagleBone/Jetson 多无内置 CAN：用 SPI MCP2515 + overlay/cape（8 MHz/16 MHz 晶振、INT GPIO）或 USB-CAN；D1 型号按 DT 启用；SocketCAN 设 bitrate 后 up，两端 120Ω。",
        }
        errs = {
            "i2c": ["i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突）", "Remote I/O error/NACK（地址/上拉/供电错）", "i2cdetect Permission denied（i2c 组权限）", "Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚"],
            "spi": ["/dev/spidevX.Y 不存在（DT/overlay/jetson-io 未启用）", "SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）", "SPI 引脚被其他外设占用（pinmux 冲突）", "SPI 时钟过高或走线过长导致 CRC/数据错"],
            "uart": ["串口设备不存在（DT alias/驱动未加载）", "串口乱码（波特率/时钟或 TX/RX 接反/未共地）", "console 占用导致登录/业务冲突", "Permission denied（tty/dialout 组权限）"],
            "can": ["can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用）", "ip link set can0 up 失败（收发器/时钟/中断引脚错）", "bus-off/error-passive（终端缺失/无 ACK/位定时错）", "candump 无数据（TX/RX 接反或未共地）"],
        }
    return {
        "i2c": B(i2c_inst, _extract_pins(key, r"I2C|SDA|SCL|TWI", pins_i2c), ["i2c-dev", "i2c-core", "i2c-tools", "DT i2c 节点", "pinctrl i2c 复用"],
                 ["ioctl(I2C_RDWR)/I2C_SMBUS", "libi2c i2c_smbus_read_byte_data()", "i2cdetect/i2cget/i2cset/i2ctransfer", "DT：&i2cX { status = \"okay\"; }", "dtoverlay/DT overlay"], errs["i2c"], notes["i2c"], _add_cmds(key, *i2c_cmds)),
        "spi": B(spi_inst, _extract_pins(key, r"SPI|SCK|MOSI|MISO|CS", pins_spi), ["spidev", "spi-core", "DT spi 节点", "pinctrl spi 复用", "spidev_test"],
                 ["ioctl(SPI_IOC_MESSAGE)", "spi_sync()（内核）", "spidev_test", "spidev 节点配置", "dtoverlay/DT overlay"], errs["spi"], notes["spi"], _add_cmds(key, *spi_cmds)),
        "uart": B(uart_inst, _extract_pins(key, r"UART|TX|RX|串口|tty", pins_uart), ["serial_core", "tty/serial", "termios", "DT aliases/serial", "RS485 属性"],
                 ["open()/tcsetattr()/read()/write()", "stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb", "termios cfsetspeed()", "ioctl(TIOCSRS485)", "minicom/picocom"], errs["uart"], notes["uart"], _add_cmds(key, *uart_cmds)),
        "can": B(can_inst, _extract_pins(key, r"CAN|SPI|MCP2515", pins_can), ["SocketCAN can_raw", "can_bcm", "DT can 节点", "MCP2515 spi-can 驱动", "netdev can"],
                 ["socket(PF_CAN, SOCK_RAW, CAN_RAW)", "bind()/sendto()/recvfrom()", "ip link set canX up type can bitrate 500000", "candump/cansend/cangen", "ip -details -statistics link show can0"], errs["can"], notes["can"], _add_cmds(key, *can_cmds)),
    }


for _k in ("rpi", "rockchip", "allwinner", "other-sbc", "linux-tools"):
    BUS[_k] = _linux_bus(_k)

# sanity: all non-cross keys should have bus metadata
_MISSING = [k for k, v in SUB.items() if v.get("kind", "single") == "single" and k not in BUS]
if _MISSING:
    raise RuntimeError("missing R03 bus metadata: %s" % _MISSING)


def combine_bus(a_key, b_key):
    """组合两个单平台/工具端子类的总线元数据（用于跨系列/跨平台页）。"""
    A, Bm = BUS[a_key], BUS[b_key]
    la, lb = SUB[a_key]["label"], SUB[b_key]["label"]
    out = {}
    for bn in ("i2c", "spi", "uart", "can"):
        a, b = A[bn], Bm[bn]
        out[bn] = {
            "inst": f"{la}：{a['inst']}；{lb}：{b['inst']}",
            "pins": [f"{la}：{x}" for x in a["pins"]] + [f"{lb}：{x}" for x in b["pins"]],
            "regs": [f"{la}：{x}" for x in a["regs"]] + [f"{lb}：{x}" for x in b["regs"]],
            "apis": [f"{la}：{x}" for x in a["apis"]] + [f"{lb}：{x}" for x in b["apis"]],
            "errs": [f"{la}：{x}" for x in a["errs"]] + [f"{lb}：{x}" for x in b["errs"]],
            "note": f"{la}：{a['note']}；{lb}：{b['note']}",
            "cmds": a["cmds"] + [c for c in b["cmds"] if c not in a["cmds"]],
        }
    return out
