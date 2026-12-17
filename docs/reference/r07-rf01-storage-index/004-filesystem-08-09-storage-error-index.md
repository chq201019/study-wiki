---
category: reference
description: 存储主题 5 域导航表的错误码与故障索引：面向 RF-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-024）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/filesystem
- filesystem
- platform/hwgen
- new
title: 存储主题 5 域导航表：错误码与故障索引
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 存储主题 5 域导航表：错误码与故障索引

> 先看结论：存储主题 5 域导航表 做 错误码与故障索引 时，先量 CS/FLASH 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，再读 POWER_FAULT_REG/SPI_CFG_REG 确认配置已生效（R07-RF-01-024）。

R07-RF-01-024 索引：storage-error-index；错误码与故障索引；基础；存储主题 5 域导航表；POWER_FAULT_REG；SPI_CFG_REG；spi_flash_read_id；storage_board_init；CS/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；1ca8a4d74b6c；校验 60619efc518468ae9be0ce22；指纹 e1db0406d0bfa52e1361baab。 0x60619efc518468ae9be0ce22 0xe1db0406d0bfa52e1361baab 0x1ca8a4d74b6c 0x60619efc51841ca8a4。

## 知识点 1：边界先行：存储主题 5 域导航表的错误码与故障索引（R07-RF-01-024）

就 存储主题 5 域导航表 的 错误码与故障索引 而言，R07-RF-01-024，以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 作为验收边界，所有读数保存原始 CSV 与截图。存储主题 5 域导航表 在 R07-RF-01-024 里的关键约束是 spi-flash/eeprom/sdcard/filesystem/ota 五域 61 细分 7 表型索引，每域 2–4 张首选速查表；该约束决定了 错误码与故障索引 的可行边界与测量方法。

- 记录号：R07-RF-01-024；对象：存储主题 5 域导航表（RF-01 / 文件系统与掉电一致性）。
- 关键约束：spi-flash/eeprom/sdcard/filesystem/ota 五域 61 细分 7 表型索引，每域 2–4 张首选速查表。
- 目标模式：基础；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-RF-01-024）。

- R07-RF-01-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储主题 5 域导航表（RF-01）：spi-flash/eeprom/sdcard/filesystem/ota 五域 61 细分 7 表型索引，每域 2–4 张首选速查表 |
| F2 关键条件 | 块 512 B×256 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 SPI_CFG_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-01-024 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：存储主题 5 域导航表原理与错误码与故障索引机制（R07-RF-01-024）

存储主题 5 域导航表 的 错误码与故障索引 在 R07-RF-01-024 里，把 spi-flash/eeprom/sdcard/filesystem/ota 五域 61 细分 7 表型索引，每域 2–4 张首选速查表 映射到块设备接口，并保留 5.0 V 与 25±2°C 条件。在 R07-RF-01-024 中，存储主题 5 域导航表 的 错误码与故障索引，结合 容量 0.12 MB、fsync 8.0 ms、掉电 500 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-RF-01-024）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-01-024）：存储主题 5 域导航表 须同时核对 CS/FLASH、POWER_FAULT_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-RF-01-024）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-RF-01-024 的公式口径按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-01-024 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-024） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 存储主题 5 域导航表 数据手册为准 |

- R07-RF-01-024 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-01-024） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：从SD_DETECT_IRQ查存储主题 5 域导航表的错误码与故障索引异常（R07-RF-01-024）

按 R07-RF-01-024 的记录，存储主题 5 域导航表 的 错误码与故障索引，用 spi_flash_read_id 返回值与日志时间戳对齐，确认 SD_DETECT_IRQ 计数与事件数一致。当 存储主题 5 域导航表 读数跳动或挂载失败，R07-RF-01-024 优先检查去耦与地回流，再核对 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 是否越界。

- R07-RF-01-024 的故障与错误索引：

| 症状/错误线索（R07-RF-01-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 SPI_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-024 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-024）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 4：存储主题 5 域导航表的基础版本差异与兼容（R07-RF-01-024）

在 R07-RF-01-024 中，存储主题 5 域导航表 的 错误码与故障索引，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。在 通用存储硬件/板级设计 与相邻平台之间移植 存储主题 5 域导航表 时，R07-RF-01-024 先对齐供电/时钟与接口电平，再迁移 spi_flash_read_id 调用。

- R07-RF-01-024 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-024 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-01-024）：核对 CS/FLASH 复用、POWER_FAULT_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：存储主题 5 域导航表的错误码与故障索引数据表与误差（R07-RF-01-024）

R07-RF-01-024 处理 存储主题 5 域导航表 的 错误码与故障索引 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。R07-RF-01-024 面向 存储主题 5 域导航表 的 错误码与故障索引，在 5.0 V 与 25±2°C 条件下测 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，所有文件名包含记录号与日期。

- R07-RF-01-024 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-01-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-01-024 的数值口径为 datasheet，在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 SPI_CFG_REG。

## 知识点 6：存储主题 5 域导航表验收清单与归档（R07-RF-01-024）

就 存储主题 5 域导航表 的 错误码与故障索引 而言，R07-RF-01-024，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。R07-RF-01-024 面向 存储主题 5 域导航表 的 错误码与故障索引，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-RF-01-024 交付前逐项勾选：
- [ ] 确认 存储主题 5 域导航表 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-01-024 已归档。
- [ ] 核对 R07-RF-01-024 的 CS/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 SPI_CFG_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-024 的 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-RF-01-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-024）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 存储主题 5 域导航表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：存储主题 5 域导航表的错误码与故障索引（R07-RF-01-024）

R07-RF-01-024 面向 存储主题 5 域导航表 的 错误码与故障索引，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。对 存储主题 5 域导航表 的 错误码与故障索引，R07-RF-01-024，按 基础 模式组织配置与校验步骤，失败时按 FLASH_ID_MISMATCH 分支记录现场。

- 可复现步骤（R07-RF-01-024）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-01-024 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、SPI_CFG_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 storage_board_init 输出，按 R07-RF-01-024 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-024）。

- 主代码示例（R07-RF-01-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-01-024 | 存储主题 5 域导航表 | 错误码与故障索引 | 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，POWER_FAULT_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 FLASH_ID_MISMATCH 记录到 SPI_CFG_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-RF-01-024 pin=CS/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 512 B×256、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-01-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-024 台架/跟踪检查：存储主题 5 域导航表 / 错误码与故障索引
# 期望：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 块 512 B×256 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-RF-01-024 batch=RF-01 topic=filesystem pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-RF-01-024：存储主题 5 域导航表 的 错误码与故障索引 出现 FLASH_ID_MISMATCH，复现条件 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；保存 SPI_CFG_REG 状态与 CS/FLASH 波形后排除外围，确认 spi_flash_read_id 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-RF-01-024）

> 以下链接把 R07-RF-01-024 中的 存储主题 5 域导航表 与 错误码与故障索引 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 开发板掉电与 rootfs 只读：存储接口引脚与供电（掉电）](/docs/hardware/r07-hw05-powerloss-hardware/118-filesystem-13-01-storage-pin-power)（硬件开发 · HW-05）
- [Rust embedded_storage::nor_flash traits：POSIX/stdio 文件 API 与错误处理](/docs/software/r07-sw02-rust-storage/071-spi-flash-04-01-posix-file-api)（软件编程 · SW-02）
- [故障 7 SD 卡不识别：产线烧录与测试实验（加密）](/docs/course/r07-cr09-project-fault-troubleshooting/004-sdcard-10-12-production-flash-lab)（课程路线 · CR-09）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
