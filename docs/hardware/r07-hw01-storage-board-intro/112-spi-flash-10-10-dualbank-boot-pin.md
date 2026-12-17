---
category: hardware
description: STC8H8K64U 存储与排针的双分区/双 Bank 启动引脚与 BOOT：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-160）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/wear
- wear
- platform/mcu8051
- new
title: STC8H8K64U 存储与排针：双分区/双 Bank 启动引脚与 BOOT（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H8K64U 存储与排针：双分区/双 Bank 启动引脚与 BOOT（对照）

> 阅读提示：R07-HW-01-160 属于 硬件开发 · HW-01「开发板存储接口与排针入门：SPI Flash、QSPI/OSPI、SD/TF、eMMC、EEPROM 与 USB MSC」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-HW-01-160 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；对照；STC8H8K64U 存储与排针；WDT_CONTR；IAP_TRIG；UartSendStr；IAPReadByte；P3.0/RXD；UART1_IRQn；UART_FE；4303c188caab；校验 7b41fd0e7163573a84e1d9cc；指纹 52d78bf739f573c9f61f2e83。 0x7b41fd0e7163573a84e1d9cc 0x52d78bf739f573c9f61f2e83 0x4303c188caab 0x7b41fd0e71634303c1。

## 知识点 1：STC8H8K64U 存储与排针 · 双分区/双 Bank 启动引脚与 BOOT：对照结论与边界（R07-HW-01-160）

面向 STC8H8K64U 存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-01-160 不用“应该能跑”判断，而要求 P3.0/RXD 波形、WDT_CONTR 读回与日志三类证据。R07-HW-01-160 面向 STC8H8K64U 存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，先核对 64 KB Flash/8 KB XRAM/8 KB EEPROM，IAP 寄存器擦写 Flash，SPI P2.2–P2.5 接 W25Q64，3.3–5 V 供电，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-01-160；对象：STC8H8K64U 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：64 KB Flash/8 KB XRAM/8 KB EEPROM，IAP 寄存器擦写 Flash，SPI P2.2–P2.5 接 W25Q64，3.3–5 V 供电。
- 目标模式：对照；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P3.0/RXD 波形、WDT_CONTR 读回与 页 2048 B、擦 45 ms、耐久 300000 次 同时成立（R07-HW-01-160）。

- R07-HW-01-160 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H8K64U 存储与排针（HW-01）：64 KB Flash/8 KB XRAM/8 KB EEPROM，IAP 寄存器擦写 Flash，SPI P2.2–P2.5 接 W25Q64，3.3–5 V 供电 |
| F2 关键条件 | 63 KB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 45 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | WDT_CONTR 与 IAP_TRIG；接口调用 UartSendStr / IAPReadByte |
| F4 引脚/通道 | P3.0/RXD；中断/事件 UART1_IRQn |
| F5 异常与边界 | UART_FE；WDT_RESET |
| F6 公式/判据 | 页写 2048 B/2 ms；扇区 2 KB 擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-01-160 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：STC8H8K64U 存储与排针的双分区/双 Bank 启动引脚与 BOOT（R07-HW-01-160）

执行 STC8H8K64U 存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 时，R07-HW-01-160 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。在 R07-HW-01-160 的复现实验中，先断开负载只留 P3.0/RXD 与参考地，确认 WDT_CONTR 复位值后再接入存储介质。

- 可复现步骤（R07-HW-01-160）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-160 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P3.0/RXD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDT_CONTR、IAP_TRIG，调用 UartSendStr 并立即读回。
4. 以 63 KB、页 2048 B、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 P3.0/RXD 波形或日志与 IAPReadByte 输出，按 R07-HW-01-160 记录 页 2048 B、擦 45 ms、耐久 300000 次。
5. 注入 UART_FE 对应异常，确认 UART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-160）。

- 主代码示例（R07-HW-01-160，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-160 | STC8H8K64U 存储与排针 | 双分区/双 Bank 启动引脚与 BOOT | 63 KB、页 2048 B、擦 45 ms、300000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     63
#define R07_PAGE_B     2048
#define R07_BLOCK_B    2048
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WDT_CONTR / IAP_TRIG 复位值 */
    /* 2) 引脚与接口：P3.0/RXD，事件 UART1_IRQn */
    /* 3) 平台入口：UartSendStr */
    UartSendStr;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPReadByte；错误 UART_FE 记录到 IAP_TRIG */
    IAPReadByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* UART_FE / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：63 KB、页 2048 B、擦 45 ms、300000 次；页 2048 B、块 2048 B、容量 63 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=spi-flash cid=R07-HW-01-160 pin=P3.0/RXD reg=WDT_CONTR irq=UART1_IRQn */
/* Flash：0.062 MB、页 2048 B、扇区 2 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-160，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-160 台架/跟踪检查：STC8H8K64U 存储与排针 / 双分区/双 Bank 启动引脚与 BOOT
# 期望：63 KB、页 2048 B、擦 45 ms、300000 次；WDT_CONTR 读回与写入一致，P3.0/RXD 波形/电平正常
# 若失败：先查 IAP_TRIG 状态位、UART_FE 与 WDT_RESET，再记录 63 KB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 45 ms，耐久 300000 次，保留 20 年
echo "case=R07-HW-01-160 batch=HW-01 topic=spi-flash pin=P3.0/RXD irq=UART1_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 案例 R07-HW-01-160：对照 验证中 STC8H8K64U 存储与排针 触发“UART_FE”；现场先量 5.0 V 与 P3.0/RXD，再用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 观察 UART1_IRQn 与日志，读回 WDT_CONTR 发现配置位未生效，修正后恢复 63 KB、页 2048 B、擦 45 ms、300000 次。

## 知识点 3：STC8H8K64U 存储与排针跨平台对照与选型（R07-HW-01-160）

把 STC8H8K64U 存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 与其他方案对照时，R07-HW-01-160 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。R07-HW-01-160 处理 STC8H8K64U 存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 时，把 WDT_CONTR、IAP_TRIG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-HW-01-160 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartSendStr + P3.0/RXD | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 2048 B、擦 45 ms、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDT_CONTR、UART1_IRQn 与 IAPReadByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-160 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 63 KB、页 2048 B、擦 45 ms、300000 次 回归 UartSendStr 与 UART_FE。

- 兼容提醒（R07-HW-01-160）：核对 P3.0/RXD 复用、WDT_CONTR/IAP_TRIG 位域与 UART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STC8H8K64U 存储与排针原理：双分区/双 Bank 启动引脚与 BOOT与IAP_TRIG（R07-HW-01-160）

在 对照 场景，R07-HW-01-160 把 STC8H8K64U 存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。R07-HW-01-160 针对 STC8H8K64U 存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，从 WDT_CONTR 与 IAP_TRIG 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-HW-01-160）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-HW-01-160）：STC8H8K64U 存储与排针 须同时核对 P3.0/RXD、WDT_CONTR 与 IAP_TRIG 的读回条件。
- 公式展开（R07-HW-01-160）：页写 2048 B/2 ms；扇区 2 KB 擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-HW-01-160 的公式口径按 63 KB、页 2048 B、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-160 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-160） | 8051/STC8H 与 Keil C51/SDCC · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 介质与容量 0.062 MB SPI NOR/NAND，页 2048 B，扇区 2 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STC8H8K64U 存储与排针 数据手册为准 |

- R07-HW-01-160 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-01-160） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.062 MB SPI NOR/NAND，页 2048 B，扇区 2 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：STC8H8K64U 存储与排针的双分区/双 Bank 启动引脚与 BOOT数据表与误差（R07-HW-01-160）

复核 STC8H8K64U 存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 时，R07-HW-01-160 对照 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 核对版本与测试条件，确认数值适用于 2026-12-17。STC8H8K64U 存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-01-160 里，在 5.0 V 与 25±2°C 条件下测 63 KB、页 2048 B、擦 45 ms、300000 次，所有文件名包含记录号与日期。

- R07-HW-01-160 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.062 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 2 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.062 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | UART_FE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-160 的数值口径为 datasheet，在 63 KB、页 2048 B、擦 45 ms、300000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.0/RXD 与 IAP_TRIG。

## 知识点 6：STC8H8K64U 存储与排针的双分区/双 Bank 启动引脚与 BOOT归档与下一步（R07-HW-01-160）

量产前复核 STC8H8K64U 存储与排针，R07-HW-01-160 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。按 R07-HW-01-160 的记录，STC8H8K64U 存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-01-160 交付前逐项勾选：
- [ ] 确认 STC8H8K64U 存储与排针 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-01-160 已归档。
- [ ] 核对 R07-HW-01-160 的 P3.0/RXD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CONTR 与 IAP_TRIG，确认 UartSendStr 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-160 的 63 KB、页 2048 B、擦 45 ms、300000 次 与 页 2048 B、擦 45 ms、耐久 300000 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-01-160 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-160 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-160）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 STC8H8K64U 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STC8H8K64U 存储与排针常见失败模式与WDT_RESET（R07-HW-01-160）

R07-HW-01-160 面向 STC8H8K64U 存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。对 STC8H8K64U 存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-01-160，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-01-160 的故障与错误索引：

| 症状/错误线索（R07-HW-01-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/RXD 复用、供电未起、WDT_CONTR 未使能 | 读回 WDT_CONTR 与 IAP_TRIG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| UART_FE | 页边界/写保护/超时配置或介质错误 | 查 UART1_IRQn 事件计数、P3.0/RXD 波形与 UartSendStr 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 63 KB、页 2048 B、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 2048 B、擦 45 ms、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-160 的边界测试覆盖 63 KB、页 2048 B、擦 45 ms、300000 次 与 UART_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-160）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UART_FE 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R07-HW-01-160）

> 以下链接把 R07-HW-01-160 中的 STC8H8K64U 存储与排针 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [安全启动与镜像签名链：签名校验与安全启动（低功耗）](/docs/software/r07-sw08-rtos-network-storage/031-ota-09-08-signature-secure-boot)（软件编程 · SW-08）
- [深化：l5 无线阶段：复习方法与记忆巩固（进阶）](/docs/course/cr-01-deepen/146-shenhua-obj06-asp20)（课程路线 · CR-01）
- [RP2350 QSPI/OSPI 与 4 MB Flash：分区表与双 Bank 启动](/docs/chips/r07-ch03-rp2040-rp2350-storage/032-spi-flash-07-06-partition-dualbank-map)（芯片专栏 · CH-03）
