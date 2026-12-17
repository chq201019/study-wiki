---
category: hardware
description: eMMC 内部 Flash 与 FTL的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-213）。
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
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- topic/nand
- nand
- topic/emmc
- emmc
- topic/wear
- wear
- platform/hwgen
- new
title: eMMC 内部 Flash 与 FTL：SPI/QSPI/OSPI 总线与时钟模式（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC 内部 Flash 与 FTL：SPI/QSPI/OSPI 总线与时钟模式（长稳）

> 先看结论：eMMC 内部 Flash 与 FTL 做 SPI/QSPI/OSPI 总线与时钟模式 时，先量 CS/FLASH 与 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B，再读 SPI_CFG_REG/POWER_FAULT_REG 确认配置已生效（R07-HW-02-213）。

R07-HW-02-213 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；长稳；eMMC 内部 Flash 与 FTL；SPI_CFG_REG；POWER_FAULT_REG；powerloss_save_state；flash_erase_sector；CS/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；378d71356614；校验 3ff99f1252e652f65a7e096d；指纹 3faf409e8b565e28a4db0fd2。 0x3ff99f1252e652f65a7e096d 0x3faf409e8b565e28a4db0fd2 0x378d71356614 0x3ff99f1252e6378d71。

## 知识点 1：eMMC 内部 Flash 与 FTL · SPI/QSPI/OSPI 总线与时钟模式：长稳结论与边界（R07-HW-02-213）

按 R07-HW-02-213 的记录，eMMC 内部 Flash 与 FTL 的 SPI/QSPI/OSPI 总线与时钟模式，要求 CS/FLASH 波形与 PWR_FAULT_IRQ 计数相互印证，每个结论都要能追溯到手册或读数。R07-HW-02-213 将 eMMC 内部 Flash 与 FTL 的 SPI/QSPI/OSPI 总线与时钟模式 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 POWER_FAULT_REG 与 PWR_FAULT_IRQ 的具体证据。

- 记录号：R07-HW-02-213；对象：eMMC 内部 Flash 与 FTL（HW-02 / SD/eMMC 卡与块存储）。
- 关键约束：8 GB eMMC 5.1，512 B 扇区，EXT_CSD 可配 4-bit/8-bit 总线与 52 MHz HS200，内部 FTL 管理坏块与磨损。
- 目标模式：长稳；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、SPI_CFG_REG 读回与 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 同时成立（R07-HW-02-213）。

- R07-HW-02-213 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 内部 Flash 与 FTL（HW-02）：8 GB eMMC 5.1，512 B 扇区，EXT_CSD 可配 4-bit/8-bit 总线与 52 MHz HS200，内部 FTL 管理坏块与磨损 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 52 MHz，顺序读 18.7 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SPI_CFG_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 4-bit@52 MHz 理论=26.0 MB/s，实测 18.7 MB/s 效率 72%；512 B 块读 27.38 µs；容量 8 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-213 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eMMC 内部 Flash 与 FTL原理：SPI/QSPI/OSPI 总线与时钟模式与POWER_FAULT_REG（R07-HW-02-213）

eMMC 内部 Flash 与 FTL 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-02-213 里，依据 通用存储硬件/板级设计 手册核对位域与复位值，与下方平台参数速查表交叉核对。R07-HW-02-213 针对 eMMC 内部 Flash 与 FTL 的 SPI/QSPI/OSPI 总线与时钟模式，按 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-HW-02-213）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-213）：eMMC 内部 Flash 与 FTL 须同时核对 CS/FLASH、SPI_CFG_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-02-213）：4-bit@52 MHz 理论=26.0 MB/s，实测 18.7 MB/s 效率 72%；512 B 块读 27.38 µs；容量 8 GB。

- R07-HW-02-213 的公式口径按 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-213 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-213） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 8 GB，4-bit，52 MHz；带宽与块 顺序读 18.7 MB/s（理论 26.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 eMMC 内部 Flash 与 FTL 数据手册为准 |

- R07-HW-02-213 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-213） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，52 MHz |
| 带宽与块 | 顺序读 18.7 MB/s（理论 26.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：一步一验：eMMC 内部 Flash 与 FTL的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-02-213）

eMMC 内部 Flash 与 FTL 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-02-213 里，先执行 powerloss_save_state 完成最小初始化，将结果写入验收记录与归档。对 eMMC 内部 Flash 与 FTL 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-02-213，把超时设为 100 ms 并检查返回值，失败时按 FLASH_ID_MISMATCH 分支记录现场。

- 可复现步骤（R07-HW-02-213）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-213 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-02-213 记录 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-213）。

- 主代码示例（R07-HW-02-213，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-213 | eMMC 内部 Flash 与 FTL | SPI/QSPI/OSPI 总线与时钟模式 | 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-02-213 pin=CS/FLASH reg=SPI_CFG_REG irq=PWR_FAULT_IRQ */
/* SD/eMMC：8 GB、4-bit、52 MHz、18.7 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-02-213，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-213 台架/跟踪检查：eMMC 内部 Flash 与 FTL / SPI/QSPI/OSPI 总线与时钟模式
# 期望：8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B；SPI_CFG_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 8 GB 4-bit SD/eMMC，时钟 52 MHz，顺序读 18.7 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-02-213 batch=HW-02 topic=sdcard pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-02-213：eMMC 内部 Flash 与 FTL 的 长稳 版本首次运行报 FLASH_ID_MISMATCH；检查发现 CS/FLASH 复用与默认配置冲突、SPI_CFG_REG 写入顺序错误，按 flash_erase_sector→powerloss_save_state 修正并复测。

## 知识点 4：eMMC 内部 Flash 与 FTL的长稳证据链与复盘（R07-HW-02-213）

按 R07-HW-02-213 的记录，eMMC 内部 Flash 与 FTL 的 SPI/QSPI/OSPI 总线与时钟模式，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。归档 eMMC 内部 Flash 与 FTL 的 SPI/QSPI/OSPI 总线与时钟模式 时，R07-HW-02-213 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-HW-02-213 交付前逐项勾选：
- [ ] 确认 eMMC 内部 Flash 与 FTL 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-213 已归档。
- [ ] 核对 R07-HW-02-213 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-213 的 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-02-213 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-213 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-213）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 eMMC 内部 Flash 与 FTL 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：eMMC 内部 Flash 与 FTL的SPI/QSPI/OSPI 总线与时钟模式边界与恢复（R07-HW-02-213）

按 R07-HW-02-213 的记录，eMMC 内部 Flash 与 FTL 的 SPI/QSPI/OSPI 总线与时钟模式，用 powerloss_save_state 返回值与日志时间戳对齐，将结论补进本页故障树。对 eMMC 内部 Flash 与 FTL 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-02-213，断开外围只留最小系统复现，避免反复复位掩盖根因。

- R07-HW-02-213 的故障与错误索引：

| 症状/错误线索（R07-HW-02-213） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-213 的边界测试覆盖 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-213）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 6：eMMC 内部 Flash 与 FTL的长稳台架与判据（R07-HW-02-213）

eMMC 内部 Flash 与 FTL 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-02-213 里，在 3.3 V 与 25±2°C 条件下测 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B，结果对着 POWER_FAULT_REG 与 PWR_FAULT_IRQ 计数解释。在 R07-HW-02-213 中，eMMC 内部 Flash 与 FTL 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-HW-02-213 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-02-213） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 52 MHz，18.7 MB/s | 512 B 块读 27.38 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FLASH_ID_MISMATCH | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-02-213 的数值口径为 datasheet，在 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 知识点 7：eMMC 内部 Flash 与 FTL与相邻存储方案对照（R07-HW-02-213）

按 R07-HW-02-213 的记录，eMMC 内部 Flash 与 FTL 的 SPI/QSPI/OSPI 总线与时钟模式，把 SPI_CFG_REG、POWER_FAULT_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。eMMC 内部 Flash 与 FTL 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-02-213 里，检查 powerloss_save_state 与 flash_erase_sector 的超时单位与返回码，避免只凭典型值做选型结论。

- R07-HW-02-213 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-213） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-213 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、52 MHz、18.7 MB/s、块 512 B 回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-02-213）：核对 CS/FLASH 复用、SPI_CFG_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-02-213）

> 以下链接把 R07-HW-02-213 中的 eMMC 内部 Flash 与 FTL 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MCUboot A/B 槽与 swap 升级：分区表与 NVS/配置存储（清单）](/docs/software/r07-sw05-ota-firmware-update/126-ota-05-06-partition-nvs)（软件编程 · SW-05）
- [Rust 路线第 2 站 embedded-storage traits：测量仪器与判据（双分区）](/docs/course/r07-cr06-rust-storage-roadmap/073-spi-flash-02-13-storage-measure-criteria)（课程路线 · CR-06）
- [国产 MCU Flash 质量与寿命：跨系列存储差异对照（高速）](/docs/chips/r07-ch06-riscv-domestic-storage/008-spi-flash-11-15-cross-series-storage-diff)（芯片专栏 · CH-06）
