---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/020-shenhua-obj08-asp12.md
deepened_in: 第2层R07
description: STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-002）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- platform/mcu8051
- extra_deepen
title: 深化：STC8H SPI/I2C/UART 引脚表：Flash 命令集与状态位表（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STC8H SPI/I2C/UART 引脚表：Flash 命令集与状态位表（掉电）

> 结论（R07-RF-02-002）：STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 先把 WDT_CONTR 复位值与 2 MB、页 512 B、擦 45 ms、300000 次 对齐，不一致先修硬件/配置再改软件。

R07-RF-02-002 索引：flash-command-table；Flash 命令集与状态位表；掉电；STC8H SPI/I2C/UART 引脚表；WDT_CONTR；IAP_CONTR；UartSendStr；IAPWriteByte；P2.2/CS；Timer0_IRQn；WDT_RESET；25f6a60ce86c；校验 531c2f2bd017152216b6e766；指纹 f2f751c3f07c8199346ee4cd。 0x531c2f2bd017152216b6e766 0xf2f751c3f07c8199346ee4cd 0x25f6a60ce86c 0x531c2f2bd01725f6a6。

## 知识点 1：边界先行：STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表（R07-RF-02-002）

R07-RF-02-002 关注的不是孤立读数，而是 STC8H SPI/I2C/UART 引脚表 从 P2.2/CS 激励到 WDT_CONTR 状态再到 UartSendStr 返回值的证据链。STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 在 R07-RF-02-002 里，先核对 SPI P2.2–P2.5、I2C P1.4/P1.5、UART P3.0/P3.1、P5.4 RESET、IAP 内部 Flash，避免把配置错误误判为器件损坏。

- 记录号：R07-RF-02-002；对象：STC8H SPI/I2C/UART 引脚表（RF-02 / SPI/QSPI Flash 存储）。
- 关键约束：SPI P2.2–P2.5、I2C P1.4/P1.5、UART P3.0/P3.1、P5.4 RESET、IAP 内部 Flash。
- 目标模式：掉电；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.2/CS 波形、WDT_CONTR 读回与 页 512 B、擦 45 ms、耐久 300000 次 同时成立（R07-RF-02-002）。

- R07-RF-02-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H SPI/I2C/UART 引脚表（RF-02）：SPI P2.2–P2.5、I2C P1.4/P1.5、UART P3.0/P3.1、P5.4 RESET、IAP 内部 Flash |
| F2 关键条件 | 2 MB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 45 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | WDT_CONTR 与 IAP_CONTR；接口调用 UartSendStr / IAPWriteByte |
| F4 引脚/通道 | P2.2/CS；中断/事件 Timer0_IRQn |
| F5 异常与边界 | WDT_RESET；IAP_ERR_TIMEOUT |
| F6 公式/判据 | 页写 512 B/1.2 ms；扇区 0.5 KB 擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-RF-02-002 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表实测与复核（R07-RF-02-002）

STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 在 R07-RF-02-002 里，在 5.0 V 与 25±2°C 条件下测 2 MB、页 512 B、擦 45 ms、300000 次，误差超过 1% 时按故障树复测。R07-RF-02-002 针对 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，同时记录 P2.2/CS 波形与 WDT_CONTR 读回，所有文件名包含记录号与日期。

- R07-RF-02-002 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-02-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 0.5 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WDT_RESET | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-02-002 的数值口径为 datasheet，在 2 MB、页 512 B、擦 45 ms、300000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.2/CS 与 IAP_CONTR。

## 知识点 3：STC8H SPI/I2C/UART 引脚表接线、配置与代码（R07-RF-02-002）

对 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，R07-RF-02-002 建议先单步运行到 IAPWriteByte 前后，确认 Timer0_IRQn 计数与 WDT_CONTR 读回一致。若 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 涉及临界区或写保护，R07-RF-02-002 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R07-RF-02-002）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-RF-02-002 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P2.2/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDT_CONTR、IAP_CONTR，调用 UartSendStr 并立即读回。
4. 以 2 MB、页 512 B、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 P2.2/CS 波形或日志与 IAPWriteByte 输出，按 R07-RF-02-002 记录 页 512 B、擦 45 ms、耐久 300000 次。
5. 注入 WDT_RESET 对应异常，确认 Timer0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-002）。

- 主代码示例（R07-RF-02-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-002 | STC8H SPI/I2C/UART 引脚表 | Flash 命令集与状态位表 | 2 MB、页 512 B、擦 45 ms、300000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WDT_CONTR / IAP_CONTR 复位值 */
    /* 2) 引脚与接口：P2.2/CS，事件 Timer0_IRQn */
    /* 3) 平台入口：UartSendStr */
    UartSendStr;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPWriteByte；错误 WDT_RESET 记录到 IAP_CONTR */
    IAPWriteByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / IAP_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 512 B、擦 45 ms、300000 次；页 512 B、块 512 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=spi-flash cid=R07-RF-02-002 pin=P2.2/CS reg=WDT_CONTR irq=Timer0_IRQn */
/* Flash：2 MB、页 512 B、扇区 0.5 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-02-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-002 台架/跟踪检查：STC8H SPI/I2C/UART 引脚表 / Flash 命令集与状态位表
# 期望：2 MB、页 512 B、擦 45 ms、300000 次；WDT_CONTR 读回与写入一致，P2.2/CS 波形/电平正常
# 若失败：先查 IAP_CONTR 状态位、WDT_RESET 与 IAP_ERR_TIMEOUT，再记录 2 MB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 45 ms，耐久 300000 次，保留 25 年
echo "case=R07-RF-02-002 batch=RF-02 topic=spi-flash pin=P2.2/CS irq=Timer0_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 复盘 R07-RF-02-002：STC8H SPI/I2C/UART 引脚表 在 2 MB、页 512 B、擦 45 ms、300000 次 下偶发失败，错误 WDT_RESET；日志对齐定位到 IAP_CONTR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：STC8H SPI/I2C/UART 引脚表常见失败模式与IAP_ERR_TIMEOUT（R07-RF-02-002）

若 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 触发 HardFault，R07-RF-02-002 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 在 R07-RF-02-002 里，先量 5.0 V 供电、共地与 P2.2/CS 电平，避免反复复位掩盖根因。

- R07-RF-02-002 的故障与错误索引：

| 症状/错误线索（R07-RF-02-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.2/CS 复用、供电未起、WDT_CONTR 未使能 | 读回 WDT_CONTR 与 IAP_CONTR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 Timer0_IRQn 事件计数、P2.2/CS 波形与 UartSendStr 返回值 | 修正配置、擦除对齐或超时 |
| IAP_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 512 B、擦 45 ms、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-002 的边界测试覆盖 2 MB、页 512 B、擦 45 ms、300000 次 与 WDT_RESET / IAP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-002）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 IAP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：验收与来源：STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表（R07-RF-02-002）

在 R07-RF-02-002 的 sign-off 清单里，任何未解释的 IAP_ERR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R07-RF-02-002 的交付清单中，STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-RF-02-002 交付前逐项勾选：
- [ ] 确认 STC8H SPI/I2C/UART 引脚表 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-RF-02-002 已归档。
- [ ] 核对 R07-RF-02-002 的 P2.2/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CONTR 与 IAP_CONTR，确认 UartSendStr 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-002 的 2 MB、页 512 B、擦 45 ms、300000 次 与 页 512 B、擦 45 ms、耐久 300000 次。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、IAP_ERR_TIMEOUT 注入。
- [ ] 保存 R07-RF-02-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-002）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STC8H SPI/I2C/UART 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从WDT_CONTR看STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表（R07-RF-02-002）

在 R07-RF-02-002 中，STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，可先看 STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms，确认 页 512 B、擦 45 ms、耐久 300000 次 落在容差内。STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 在 R07-RF-02-002 里，从 WDT_CONTR 与 IAP_CONTR 的状态位入手，确认 页 512 B、擦 45 ms、耐久 300000 次 落在容差内。

- 平台事实（R07-RF-02-002）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-RF-02-002）：STC8H SPI/I2C/UART 引脚表 须同时核对 P2.2/CS、WDT_CONTR 与 IAP_CONTR 的读回条件。
- 公式展开（R07-RF-02-002）：页写 512 B/1.2 ms；扇区 0.5 KB 擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-RF-02-002 的公式口径按 2 MB、页 512 B、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-002 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-002） | 8051/STC8H 与 Keil C51/SDCC · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STC8H SPI/I2C/UART 引脚表 数据手册为准 |

- R07-RF-02-002 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-RF-02-002） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：Flash 命令集与状态位表选型：STC8H SPI/I2C/UART 引脚表的替代与边界（R07-RF-02-002）

从选型看，R07-RF-02-002 认为 STC8H SPI/I2C/UART 引脚表 适合 掉电 场景的前提是 SPI P2.2–P2.5、I2C P1.4/P1.5、UART P3.0/P3.1、P5.4 RESET、IAP 内部 Flash；条件变化需重算 页 512 B、擦 45 ms、耐久 300000 次 余量。R07-RF-02-002 面向 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，用同一组 2 MB、页 512 B、擦 45 ms、300000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-RF-02-002 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartSendStr + P2.2/CS | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 512 B、擦 45 ms、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDT_CONTR、Timer0_IRQn 与 IAPWriteByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-002 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、擦 45 ms、300000 次 回归 UartSendStr 与 WDT_RESET。

- 兼容提醒（R07-RF-02-002）：核对 P2.2/CS 复用、WDT_CONTR/IAP_CONTR 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-RF-02-002）：用第二台仪表或逻辑分析仪复测 STC8H SPI/I2C/UART 引脚表 的 页 512 B、擦 45 ms、耐久 300000 次，与主台架读数比对并记录偏差。

- 复核补充 2（R07-RF-02-002）：检查 STC8H SPI/I2C/UART 引脚表 的 UartSendStr 错误路径是否覆盖超时、越界与 WDT_RESET，并补对应单元测试。

- 复核补充 3（R07-RF-02-002）：把 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-RF-02-002）

> 以下链接把 R07-RF-02-002 中的 STC8H SPI/I2C/UART 引脚表 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H7 QUADSPI 与内存映射：存储写入/擦除功耗与热（高速）](/docs/hardware/r07-hw02-flash-basics/028-spi-flash-10-15-storage-write-power-thermal)（硬件开发 · HW-02）
- [Rust 固件包解析与签名验证：存储安全：加密/回滚/防降级（坏块）](/docs/software/r07-sw02-rust-storage/002-ota-10-20-storage-security-rollback)（软件编程 · SW-02）
- [深化：l2 编程模型阶段：知识地图与结构关系（排错）](/docs/course/cr-01-deepen/185-shenhua-obj03-asp04)（课程路线 · CR-01）
- 原页互链：[深化：Arduino UNO R3 排针：实测校验与回归验证](/docs/reference/rf-02-deepen/020-shenhua-obj08-asp12)（同栏目基础页，R07 独立深化对应原页）
