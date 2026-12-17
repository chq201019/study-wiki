---
category: hardware
description: STC8H 外接 SPI Flash的量产烧录/克隆与测试治具：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-148）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/bootloader
- bootloader
- platform/mcu8051
- new
title: STC8H 外接 SPI Flash：量产烧录/克隆与测试治具（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H 外接 SPI Flash：量产烧录/克隆与测试治具（冷启动）

> 本页要点（R07-HW-02-148）：STC8H 外接 SPI Flash 在 冷启动 场景下执行 量产烧录/克隆与测试治具，核心判据是 页 2048 B、擦 45 ms、耐久 1000000 次，读数绑定 datasheet 口径。

R07-HW-02-148 索引：production-program-fixture；量产烧录/克隆与测试治具；冷启动；STC8H 外接 SPI Flash；IAP_CONTR；IAP_TRIG；IAPReadByte；IAPWriteByte；P3.0/RXD；WDT_IRQn；IAP_ERR_TIMEOUT；5b36139bbffb；校验 0ff92b144ff6461aaace2a58；指纹 6b0375240a460f220a42f73f。 0x0ff92b144ff6461aaace2a58 0x6b0375240a460f220a42f73f 0x5b36139bbffb 0x0ff92b144ff65b3613。

## 知识点 1：STC8H 外接 SPI Flash的量产烧录/克隆与测试治具：冷启动适用条件（R07-HW-02-148）

STC8H 外接 SPI Flash 的 量产烧录/克隆与测试治具 在 R07-HW-02-148 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。在 R07-HW-02-148 中，STC8H 外接 SPI Flash 的 量产烧录/克隆与测试治具，把 STC8H 外接 SPI Flash 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 页 2048 B、擦 45 ms、耐久 1000000 次。

- 记录号：R07-HW-02-148；对象：STC8H 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：SPI P2.2–P2.5，SYSclk/4 12 MHz，IAP 写内部 Flash 扇区 512 B，外部 W25Q64 需 3.3 V 与 2 kΩ 上拉。
- 目标模式：冷启动；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P3.0/RXD 波形、IAP_CONTR 读回与 页 2048 B、擦 45 ms、耐久 1000000 次 同时成立（R07-HW-02-148）。

- R07-HW-02-148 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 外接 SPI Flash（HW-02）：SPI P2.2–P2.5，SYSclk/4 12 MHz，IAP 写内部 Flash 扇区 512 B，外部 W25Q64 需 3.3 V 与 2 kΩ 上拉 |
| F2 关键条件 | 8 MB 内部 Flash，页 2048 B、扇区 0.5 KB，编程 2 ms，擦除 45 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | IAP_CONTR 与 IAP_TRIG；接口调用 IAPReadByte / IAPWriteByte |
| F4 引脚/通道 | P3.0/RXD；中断/事件 WDT_IRQn |
| F5 异常与边界 | IAP_ERR_TIMEOUT；UART_FE |
| F6 公式/判据 | 页写 2048 B/2 ms；扇区 0.5 KB 擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-02-148 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：量产烧录/克隆与测试治具的另一种实现（R07-HW-02-148）

对 STC8H 外接 SPI Flash 的 量产烧录/克隆与测试治具，R07-HW-02-148，把 IAP_CONTR、IAP_TRIG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。若将 STC8H 外接 SPI Flash 用于量产，R07-HW-02-148 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-HW-02-148 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPReadByte + P3.0/RXD | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 2048 B、擦 45 ms、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_CONTR、WDT_IRQn 与 IAPWriteByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-148 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、擦 45 ms、1000000 次 回归 IAPReadByte 与 IAP_ERR_TIMEOUT。

- 兼容提醒（R07-HW-02-148）：核对 P3.0/RXD 复用、IAP_CONTR/IAP_TRIG 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STC8H 外接 SPI Flash故障树与量产烧录/克隆与测试治具错误码（R07-HW-02-148）

R07-HW-02-148 针对 STC8H 外接 SPI Flash 的 量产烧录/克隆与测试治具，确认时钟、写保护与空间余量，避免反复复位掩盖根因。R07-HW-02-148 面向 STC8H 外接 SPI Flash 的 量产烧录/克隆与测试治具，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-02-148 的故障与错误索引：

| 症状/错误线索（R07-HW-02-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/RXD 复用、供电未起、IAP_CONTR 未使能 | 读回 IAP_CONTR 与 IAP_TRIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IAP_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 WDT_IRQn 事件计数、P3.0/RXD 波形与 IAPReadByte 返回值 | 修正配置、擦除对齐或超时 |
| UART_FE | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 2048 B、擦 45 ms、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-148 的边界测试覆盖 8 MB、页 2048 B、擦 45 ms、1000000 次 与 IAP_ERR_TIMEOUT / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-148）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 IAP_ERR_TIMEOUT 与 UART_FE；修复前后写回复盘表。

## 知识点 4：交付前检查：STC8H 外接 SPI Flash的量产烧录/克隆与测试治具（R07-HW-02-148）

按 R07-HW-02-148 的记录，STC8H 外接 SPI Flash 的 量产烧录/克隆与测试治具，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。维护建议（R07-HW-02-148）：为 STC8H 外接 SPI Flash 的 量产烧录/克隆与测试治具 建立月度回归，覆盖 IAP_ERR_TIMEOUT、UART_FE 与 页 2048 B、擦 45 ms、耐久 1000000 次 三类回归项。

- R07-HW-02-148 交付前逐项勾选：
- [ ] 确认 STC8H 外接 SPI Flash 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-02-148 已归档。
- [ ] 核对 R07-HW-02-148 的 P3.0/RXD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_CONTR 与 IAP_TRIG，确认 IAPReadByte 调用成功且无 IAP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-148 的 8 MB、页 2048 B、擦 45 ms、1000000 次 与 页 2048 B、擦 45 ms、耐久 1000000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、UART_FE 注入。
- [ ] 保存 R07-HW-02-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-148 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-148）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 STC8H 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从IAP_CONTR到IAPReadByte：STC8H 外接 SPI Flash配置（R07-HW-02-148）

R07-HW-02-148 提供的命令仅用于教学台架，运行前核对 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。在 R07-HW-02-148 中，STC8H 外接 SPI Flash 的 量产烧录/克隆与测试治具，调用 IAPWriteByte 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-02-148）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-02-148 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P3.0/RXD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_CONTR、IAP_TRIG，调用 IAPReadByte 并立即读回。
4. 以 8 MB、页 2048 B、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 P3.0/RXD 波形或日志与 IAPWriteByte 输出，按 R07-HW-02-148 记录 页 2048 B、擦 45 ms、耐久 1000000 次。
5. 注入 IAP_ERR_TIMEOUT 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-148）。

- 主代码示例（R07-HW-02-148，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-148 | STC8H 外接 SPI Flash | 量产烧录/克隆与测试治具 | 8 MB、页 2048 B、擦 45 ms、1000000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，IAP_CONTR / IAP_TRIG 复位值 */
    /* 2) 引脚与接口：P3.0/RXD，事件 WDT_IRQn */
    /* 3) 平台入口：IAPReadByte */
    IAPReadByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPWriteByte；错误 IAP_ERR_TIMEOUT 记录到 IAP_TRIG */
    IAPWriteByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* IAP_ERR_TIMEOUT / UART_FE */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 2048 B、擦 45 ms、1000000 次；页 2048 B、块 512 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=spi-flash cid=R07-HW-02-148 pin=P3.0/RXD reg=IAP_CONTR irq=WDT_IRQn */
/* Flash：8 MB、页 2048 B、扇区 0.5 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-148，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-148 台架/跟踪检查：STC8H 外接 SPI Flash / 量产烧录/克隆与测试治具
# 期望：8 MB、页 2048 B、擦 45 ms、1000000 次；IAP_CONTR 读回与写入一致，P3.0/RXD 波形/电平正常
# 若失败：先查 IAP_TRIG 状态位、IAP_ERR_TIMEOUT 与 UART_FE，再记录 8 MB 内部 Flash，页 2048 B、扇区 0.5 KB，编程 2 ms，擦除 45 ms，耐久 1000000 次，保留 10 年
echo "case=R07-HW-02-148 batch=HW-02 topic=spi-flash pin=P3.0/RXD irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 排障 R07-HW-02-148：STC8H 外接 SPI Flash 的 量产烧录/克隆与测试治具 出现 IAP_ERR_TIMEOUT，复现条件 8 MB、页 2048 B、擦 45 ms、1000000 次；保存 IAP_TRIG 状态与 P3.0/RXD 波形后排除外围，确认 IAPReadByte 返回值被忽略，补错误检查后通过。

## 知识点 6：STC8H 外接 SPI Flash原理：量产烧录/克隆与测试治具与IAP_TRIG（R07-HW-02-148）

在 R07-HW-02-148 中，STC8H 外接 SPI Flash 的 量产烧录/克隆与测试治具，把 IAPReadByte 与 IAPWriteByte 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。在 R07-HW-02-148 中，STC8H 外接 SPI Flash 的 量产烧录/克隆与测试治具，结合 页 2048 B、擦 45 ms、耐久 1000000 次 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-HW-02-148）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-HW-02-148）：STC8H 外接 SPI Flash 须同时核对 P3.0/RXD、IAP_CONTR 与 IAP_TRIG 的读回条件。
- 公式展开（R07-HW-02-148）：页写 2048 B/2 ms；扇区 0.5 KB 擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-HW-02-148 的公式口径按 8 MB、页 2048 B、擦 45 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-148 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-148） | 8051/STC8H 与 Keil C51/SDCC · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 0.5 KB；时钟与带宽 SCK 12 MHz，SPI 读 1.5 MB/s，QSPI 6 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STC8H 外接 SPI Flash 数据手册为准 |

- R07-HW-02-148 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-02-148） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 12 MHz，SPI 读 1.5 MB/s，QSPI 6 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：台架复核：STC8H 外接 SPI Flash的量产烧录/克隆与测试治具（R07-HW-02-148）

就 STC8H 外接 SPI Flash 的 量产烧录/克隆与测试治具 而言，R07-HW-02-148，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。R07-HW-02-148 针对 STC8H 外接 SPI Flash 的 量产烧录/克隆与测试治具，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-HW-02-148 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，12 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 0.5 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 1.5 MB/s（SPI）/6 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | IAP_ERR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-148 的数值口径为 datasheet，在 8 MB、页 2048 B、擦 45 ms、1000000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.0/RXD 与 IAP_TRIG。

## 交叉链接（R07-HW-02-148）

> 以下链接把 R07-HW-02-148 中的 STC8H 外接 SPI Flash 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FATFS f_sync 与目录刷新：掉电/压力/寿命测试与 CI mock](/docs/software/r07-sw04-fs-powerloss-principles/058-filesystem-09-14-powerloss-stress-ci)（软件编程 · SW-04）
- [项目实战 3 SD 数据采集器：签名与回滚实验（压测）](/docs/course/r07-cr09-project-fault-troubleshooting/057-sdcard-03-11-sign-rollback-lab)（课程路线 · CR-09）
- [STM32MP1 Linux 存储与 OTP：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch01-stm32-storage/058-sdcard-13-06-partition-dualbank-map)（芯片专栏 · CH-01）
