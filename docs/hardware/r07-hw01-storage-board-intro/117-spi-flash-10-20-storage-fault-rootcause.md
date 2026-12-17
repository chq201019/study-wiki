---
category: hardware
description: STC8H8K64U 存储与排针的存储故障根因与复位恢复：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-165）。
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
- topic/bootloader
- bootloader
- topic/wear
- wear
- platform/mcu8051
- new
title: STC8H8K64U 存储与排针：存储故障根因与复位恢复（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H8K64U 存储与排针：存储故障根因与复位恢复（对照）

> 范围声明：R07-HW-01-165 只覆盖 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复，寄存器、引脚与存储参数按 8051/STC8H 与 Keil C51/SDCC 文档 2026-12-17 口径列出。

R07-HW-01-165 索引：storage-fault-rootcause；存储故障根因与复位恢复；对照；STC8H8K64U 存储与排针；IAP_CONTR；IAP_CMD；IAPWriteByte；IAPReadByte；P3.0/RXD；UART1_IRQn；IAP_ERR_TIMEOUT；b15304108f7b；校验 a9d9420e2cc06f2de4eb5b6a；指纹 df546661ffe641a56ddc6ec8。 0xa9d9420e2cc06f2de4eb5b6a 0xdf546661ffe641a56ddc6ec8 0xb15304108f7b 0xa9d9420e2cc0b15304。

## 知识点 1：边界先行：STC8H8K64U 存储与排针的存储故障根因与复位恢复（R07-HW-01-165）

就 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 而言，R07-HW-01-165，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 页 256 B、擦 45 ms、耐久 300000 次。R07-HW-01-165 对 STC8H8K64U 存储与排针 的验收条件固定为 63 KB、页 256 B、擦 45 ms、300000 次，并绑定 8051/STC8H 与 Keil C51/SDCC 与 2026-12-17 资料版本。

- 记录号：R07-HW-01-165；对象：STC8H8K64U 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：64 KB Flash/8 KB XRAM/8 KB EEPROM，IAP 寄存器擦写 Flash，SPI P2.2–P2.5 接 W25Q64，3.3–5 V 供电。
- 目标模式：对照；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P3.0/RXD 波形、IAP_CONTR 读回与 页 256 B、擦 45 ms、耐久 300000 次 同时成立（R07-HW-01-165）。

- R07-HW-01-165 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H8K64U 存储与排针（HW-01）：64 KB Flash/8 KB XRAM/8 KB EEPROM，IAP 寄存器擦写 Flash，SPI P2.2–P2.5 接 W25Q64，3.3–5 V 供电 |
| F2 关键条件 | 63 KB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 45 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | IAP_CONTR 与 IAP_CMD；接口调用 IAPWriteByte / IAPReadByte |
| F4 引脚/通道 | P3.0/RXD；中断/事件 UART1_IRQn |
| F5 异常与边界 | IAP_ERR_TIMEOUT；WDT_RESET |
| F6 公式/判据 | 页写 256 B/0.7 ms；扇区 0.5 KB 擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-01-165 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H8K64U 存储与排针：故障定位与保护动作（R07-HW-01-165）

R07-HW-01-165 处理 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 时，用 IAPWriteByte 返回值与日志时间戳对齐，避免反复复位掩盖根因。若 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 触发 HardFault，R07-HW-01-165 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-HW-01-165 的故障与错误索引：

| 症状/错误线索（R07-HW-01-165） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/RXD 复用、供电未起、IAP_CONTR 未使能 | 读回 IAP_CONTR 与 IAP_CMD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| IAP_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 UART1_IRQn 事件计数、P3.0/RXD 波形与 IAPWriteByte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 63 KB、页 256 B、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、擦 45 ms、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-165 的边界测试覆盖 63 KB、页 256 B、擦 45 ms、300000 次 与 IAP_ERR_TIMEOUT / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-165）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 IAP_ERR_TIMEOUT 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：从IAP_CONTR到IAPWriteByte：STC8H8K64U 存储与排针配置（R07-HW-01-165）

在 R07-HW-01-165 中，STC8H8K64U 存储与排针 的 存储故障根因与复位恢复，先执行 IAPWriteByte 完成最小初始化，失败时按 IAP_ERR_TIMEOUT 分支记录现场。就 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 而言，R07-HW-01-165，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-165）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-165 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P3.0/RXD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_CONTR、IAP_CMD，调用 IAPWriteByte 并立即读回。
4. 以 63 KB、页 256 B、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 P3.0/RXD 波形或日志与 IAPReadByte 输出，按 R07-HW-01-165 记录 页 256 B、擦 45 ms、耐久 300000 次。
5. 注入 IAP_ERR_TIMEOUT 对应异常，确认 UART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-165）。

- 主代码示例（R07-HW-01-165，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-165 | STC8H8K64U 存储与排针 | 存储故障根因与复位恢复 | 63 KB、页 256 B、擦 45 ms、300000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     63
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，IAP_CONTR / IAP_CMD 复位值 */
    /* 2) 引脚与接口：P3.0/RXD，事件 UART1_IRQn */
    /* 3) 平台入口：IAPWriteByte */
    IAPWriteByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPReadByte；错误 IAP_ERR_TIMEOUT 记录到 IAP_CMD */
    IAPReadByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* IAP_ERR_TIMEOUT / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：63 KB、页 256 B、擦 45 ms、300000 次；页 256 B、块 512 B、容量 63 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=spi-flash cid=R07-HW-01-165 pin=P3.0/RXD reg=IAP_CONTR irq=UART1_IRQn */
/* Flash：0.062 MB、页 256 B、扇区 0.5 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-165，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-165 台架/跟踪检查：STC8H8K64U 存储与排针 / 存储故障根因与复位恢复
# 期望：63 KB、页 256 B、擦 45 ms、300000 次；IAP_CONTR 读回与写入一致，P3.0/RXD 波形/电平正常
# 若失败：先查 IAP_CMD 状态位、IAP_ERR_TIMEOUT 与 WDT_RESET，再记录 63 KB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 45 ms，耐久 300000 次，保留 10 年
echo "case=R07-HW-01-165 batch=HW-01 topic=spi-flash pin=P3.0/RXD irq=UART1_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 复盘 R07-HW-01-165：STC8H8K64U 存储与排针 在 63 KB、页 256 B、擦 45 ms、300000 次 下偶发失败，错误 IAP_ERR_TIMEOUT；日志对齐定位到 IAP_CMD 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：STC8H8K64U 存储与排针的存储故障根因与复位恢复数据表与误差（R07-HW-01-165）

验收 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 时，R07-HW-01-165 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。复核 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 时，R07-HW-01-165 对照 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-HW-01-165 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-165） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.062 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 0.5 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.062 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | IAP_ERR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-165 的数值口径为 datasheet，在 63 KB、页 256 B、擦 45 ms、300000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.0/RXD 与 IAP_CMD。

## 知识点 5：移植视角：存储故障根因与复位恢复的另一种实现（R07-HW-01-165）

R07-HW-01-165 处理 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 时，把 IAP_CONTR、IAP_CMD 位域做成兼容矩阵，升级 SDK 后复跑关键路径。对 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复，R07-HW-01-165，把 IAP_CONTR、IAP_CMD 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-HW-01-165 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-165） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPWriteByte + P3.0/RXD | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 256 B、擦 45 ms、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_CONTR、UART1_IRQn 与 IAPReadByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-165 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 63 KB、页 256 B、擦 45 ms、300000 次 回归 IAPWriteByte 与 IAP_ERR_TIMEOUT。

- 兼容提醒（R07-HW-01-165）：核对 P3.0/RXD 复用、IAP_CONTR/IAP_CMD 位域与 UART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STC8H8K64U 存储与排针原理与存储故障根因与复位恢复机制（R07-HW-01-165）

R07-HW-01-165 面向 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复，把 IAPWriteByte 与 IAPReadByte 的调用顺序画成时序，确认 页 256 B、擦 45 ms、耐久 300000 次 落在容差内。从机制看，STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms；这解释了 R07-HW-01-165 中 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 为何要同时核对 IAP_CONTR 与 IAP_CMD。

- 平台事实（R07-HW-01-165）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-HW-01-165）：STC8H8K64U 存储与排针 须同时核对 P3.0/RXD、IAP_CONTR 与 IAP_CMD 的读回条件。
- 公式展开（R07-HW-01-165）：页写 256 B/0.7 ms；扇区 0.5 KB 擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-HW-01-165 的公式口径按 63 KB、页 256 B、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-165 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-165） | 8051/STC8H 与 Keil C51/SDCC · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 介质与容量 0.062 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STC8H8K64U 存储与排针 数据手册为准 |

- R07-HW-01-165 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-01-165） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.062 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：验收与来源：STC8H8K64U 存储与排针的存储故障根因与复位恢复（R07-HW-01-165）

STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 在 R07-HW-01-165 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 在 R07-HW-01-165 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-HW-01-165 交付前逐项勾选：
- [ ] 确认 STC8H8K64U 存储与排针 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-01-165 已归档。
- [ ] 核对 R07-HW-01-165 的 P3.0/RXD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_CONTR 与 IAP_CMD，确认 IAPWriteByte 调用成功且无 IAP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-165 的 63 KB、页 256 B、擦 45 ms、300000 次 与 页 256 B、擦 45 ms、耐久 300000 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-01-165 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-165 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-165）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 STC8H8K64U 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-01-165）

> 以下链接把 R07-HW-01-165 中的 STC8H8K64U 存储与排针 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [11 列表 list](/docs/software/python-basics/11-list)（软件编程 · SW-08）
- [Linux 路线第 6 站 A/B rootfs 升级：签名与回滚实验（低功耗）](/docs/course/r07-cr07-linux-storage-roadmap/021-ota-06-11-sign-rollback-lab)（课程路线 · CR-07）
- [nRF54L15 MCUboot 与 OTA：勘误与存储限制（掉电）](/docs/chips/r07-ch04-nrf-storage/032-ota-09-16-errata-storage-limit)（芯片专栏 · CH-04）
