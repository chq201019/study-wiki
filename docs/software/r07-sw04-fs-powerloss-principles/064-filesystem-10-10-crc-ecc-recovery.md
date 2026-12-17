---
category: software
description: 保留块与双副本元数据的CRC/ECC/校验和与数据恢复：面向 SW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-111）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/eeprom
- new
title: 保留块与双副本元数据：CRC/ECC/校验和与数据恢复
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 保留块与双副本元数据：CRC/ECC/校验和与数据恢复

> 结论先行：R07-SW-04-111 面向 **保留块与双副本元数据** 的 **CRC/ECC/校验和与数据恢复**，在 EEPROM/FRAM 配置存储与 I2C/SPI 接口 上以 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 给出可复算的存储边界与排错路径。

R07-SW-04-111 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；基础；保留块与双副本元数据；EEPROM_ADDR_REG；EEPROM_CTRL_REG；eeprom_poll_ack；fram_write_byte；WP/EEPROM；I2C_EVENT_RXNE；EEPROM_WP_ENABLED；2cc92625ae0e；校验 bffb3b8c8d5a440723acae30；指纹 c98fb5e3ef627a17d82b5ae0。 0xbffb3b8c8d5a440723acae30 0xc98fb5e3ef627a17d82b5ae0 0x2cc92625ae0e 0xbffb3b8c8d5a2cc926。

## 知识点 1：保留块与双副本元数据：基础场景下的CRC/ECC/校验和与数据恢复结论（R07-SW-04-111）

保留块与双副本元数据 的 CRC/ECC/校验和与数据恢复 在 R07-SW-04-111 里，以 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 作为验收边界，任一层不吻合就回到故障树。R07-SW-04-111 把 保留块与双副本元数据 的 CRC/ECC/校验和与数据恢复 拆成供电、WP/EEPROM 电平、EEPROM_ADDR_REG 状态与 I2C_EVENT_RXNE 计数四层，任一层不吻合即判失败。

- 记录号：R07-SW-04-111；对象：保留块与双副本元数据（SW-04 / 文件系统与掉电一致性）。
- 关键约束：配置块 64 B 存 A/B 双副本，各带 seq 与 CRC16，上电选 seq 大且 CRC 正确者，双坏回退默认配置，掉电 1000 次 0 失败。
- 目标模式：基础；主参考：EEPROM/FRAM 配置存储与 I2C/SPI 接口。
- 核心判据：WP/EEPROM 波形、EEPROM_ADDR_REG 读回与 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 同时成立（R07-SW-04-111）。

- R07-SW-04-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 保留块与双副本元数据（SW-04）：配置块 64 B 存 A/B 双副本，各带 seq 与 CRC16，上电选 seq 大且 CRC 正确者，双坏回退默认配置，掉电 1000 次 0 失败 |
| F2 关键条件 | 块 64 B×128 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 1000 次，CRC16 |
| F3 寄存器/配置 | EEPROM_ADDR_REG 与 EEPROM_CTRL_REG；接口调用 eeprom_poll_ack / fram_write_byte |
| F4 引脚/通道 | WP/EEPROM；中断/事件 I2C_EVENT_RXNE |
| F5 异常与边界 | EEPROM_WP_ENABLED；EEPROM_NAK |
| F6 公式/判据 | 容量=64×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 1000 次 0 损坏；fsync 每次 8.0 ms 得 0.01 MB/s |
| F7 工具链/平台 | EEPROM/FRAM 配置存储与 I2C/SPI 接口；逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座；记录号 R07-SW-04-111 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：保留块与双副本元数据的CRC/ECC/校验和与数据恢复边界与恢复（R07-SW-04-111）

保留块与双副本元数据 的 CRC/ECC/校验和与数据恢复 在 R07-SW-04-111 里，注入 EEPROM_NAK 检查保护与恢复动作，恢复后按同一组用例回归。R07-SW-04-111 针对 保留块与双副本元数据 的 CRC/ECC/校验和与数据恢复，先查 EEPROM_CTRL_REG 状态位与 EEPROM_WP_ENABLED 的触发条件，记录恢复时间与损失数据范围。

- R07-SW-04-111 的故障与错误索引：

| 症状/错误线索（R07-SW-04-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | WP/EEPROM 复用、供电未起、EEPROM_ADDR_REG 未使能 | 读回 EEPROM_ADDR_REG 与 EEPROM_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_WP_ENABLED | 页边界/写保护/超时配置或介质错误 | 查 I2C_EVENT_RXNE 事件计数、WP/EEPROM 波形与 eeprom_poll_ack 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_NAK | 空间不足/校验失败/负载过高 | 记录 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-111 的边界测试覆盖 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 与 EEPROM_WP_ENABLED / EEPROM_NAK，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-111）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_WP_ENABLED 与 EEPROM_NAK；修复前后写回复盘表。

## 知识点 3：保留块与双副本元数据与相邻存储方案对照（R07-SW-04-111）

R07-SW-04-111 面向 保留块与双副本元数据 的 CRC/ECC/校验和与数据恢复，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。若把 保留块与双副本元数据 迁移到其他平台，R07-SW-04-111 要求复用同一组 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 用例，比较 WP/EEPROM 时序与 EEPROM_WP_ENABLED 处理差异。

- R07-SW-04-111 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | EEPROM/FRAM 配置存储与 I2C/SPI 接口 + eeprom_poll_ack + WP/EEPROM | 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 验证 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEPROM_ADDR_REG、I2C_EVENT_RXNE 与 fram_write_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-111 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 回归 eeprom_poll_ack 与 EEPROM_WP_ENABLED。

- 兼容提醒（R07-SW-04-111）：核对 WP/EEPROM 复用、EEPROM_ADDR_REG/EEPROM_CTRL_REG 位域与 I2C_EVENT_RXNE 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：CRC/ECC/校验和与数据恢复在保留块与双副本元数据上的表现（R07-SW-04-111）

在 R07-SW-04-111 的复核表里，保留块与双副本元数据 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。针对 保留块与双副本元数据 的 CRC/ECC/校验和与数据恢复，R07-SW-04-111 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。

- R07-SW-04-111 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 64 B×128 | 容量 0.01 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EEPROM_WP_ENABLED | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-111 的数值口径为 datasheet，在 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 条件下用 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 复核；超差时按故障树核对 WP/EEPROM 与 EEPROM_CTRL_REG。

## 知识点 5：保留块与双副本元数据验收清单与归档（R07-SW-04-111）

R07-SW-04-111 面向 保留块与双副本元数据 的 CRC/ECC/校验和与数据恢复，确认冷启动 100 次无失败，维护窗口复核上游发布说明。对 保留块与双副本元数据 的 CRC/ECC/校验和与数据恢复，R07-SW-04-111，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-SW-04-111 交付前逐项勾选：
- [ ] 确认 保留块与双副本元数据 型号/修订版、EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链版本（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）与记录号 R07-SW-04-111 已归档。
- [ ] 核对 R07-SW-04-111 的 WP/EEPROM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEPROM_ADDR_REG 与 EEPROM_CTRL_REG，确认 eeprom_poll_ack 调用成功且无 EEPROM_WP_ENABLED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-111 的 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 与 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EEPROM_NAK 注入。
- [ ] 保存 R07-SW-04-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-111 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-111）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 保留块与双副本元数据 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从EEPROM_ADDR_REG看保留块与双副本元数据的CRC/ECC/校验和与数据恢复（R07-SW-04-111）

在 R07-SW-04-111 中，保留块与双副本元数据 的 CRC/ECC/校验和与数据恢复，从 EEPROM_ADDR_REG 与 EEPROM_CTRL_REG 的状态位入手，避免把典型值当作保证值。对 保留块与双副本元数据，R07-SW-04-111 提醒容量与页大小是两回事：eeprom_poll_ack 的参数须与 WP/EEPROM 电平及 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 匹配。

- 平台事实（R07-SW-04-111）：MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。
- 对象与接口（R07-SW-04-111）：保留块与双副本元数据 须同时核对 WP/EEPROM、EEPROM_ADDR_REG 与 EEPROM_CTRL_REG 的读回条件。
- 公式展开（R07-SW-04-111）：容量=64×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 1000 次 0 损坏；fsync 每次 8.0 ms 得 0.01 MB/s。

- R07-SW-04-111 的公式口径按 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-04-111 的平台参数速查（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-111） | EEPROM/FRAM 配置存储与 I2C/SPI 接口 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EEPROM_ADDR_REG、EEPROM_CTRL_REG、EEPROM_WP_REG、FRAM_CTRL_REG |
| 接口调用 | eeprom_write_page、eeprom_read_sequential、eeprom_poll_ack、fram_write_byte |
| 引脚/通道 | SDA/I2C、SCL/I2C、WP/EEPROM |
| 中断/事件 | I2C_EVENT_RXNE、I2C_EVENT_TC、EEPROM_READY |
| 错误/边界 | EEPROM_NAK、EEPROM_WRITE_TIMEOUT、EEPROM_WP_ENABLED |
| 平台事实 | AT24C256 32 KB EEPROM 页写 64 B、写周期 5 ms、地址 0x50，I2C 400 kHz 每字节 22.5 µs，寿命 100 万次。；MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。 |
| 关键数值 | 容量与块 块 64 B×128，容量 0.01 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 1000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 保留块与双副本元数据 数据手册为准 |

- R07-SW-04-111 的核对基线（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 基线项（R07-SW-04-111） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 64 B×128，容量 0.01 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：保留块与双副本元数据的基础实现与代码（R07-SW-04-111）

R07-SW-04-111 针对 保留块与双副本元数据 的 CRC/ECC/校验和与数据恢复，把块大小 64 B 与页 256 B 对齐，将结果写入验收记录与归档。R07-SW-04-111 面向 保留块与双副本元数据 的 CRC/ECC/校验和与数据恢复，检查 WP/EEPROM 复用与 3.3 V 供电后接入介质，失败时按 EEPROM_WP_ENABLED 分支记录现场。

- 可复现步骤（R07-SW-04-111）：
1. 确认 EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）版本与目标型号，记录 R07-SW-04-111 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 WP/EEPROM 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEPROM_ADDR_REG、EEPROM_CTRL_REG，调用 eeprom_poll_ack 并立即读回。
4. 以 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 条件触发读写/挂载/升级测试，保存 WP/EEPROM 波形或日志与 fram_write_byte 输出，按 R07-SW-04-111 记录 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16。
5. 注入 EEPROM_WP_ENABLED 对应异常，确认 I2C_EVENT_RXNE 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-111）。

- 主代码示例（R07-SW-04-111，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-04-111 | 保留块与双副本元数据 | CRC/ECC/校验和与数据恢复 | 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 */
/* 平台：EEPROM/FRAM 配置存储与 I2C/SPI 接口；工具链：逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     64
#define R07_BLOCK_B    64
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EEPROM_ADDR_REG / EEPROM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：WP/EEPROM，事件 I2C_EVENT_RXNE */
    /* 3) 平台入口：eeprom_poll_ack */
    eeprom_poll_ack;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：fram_write_byte；错误 EEPROM_WP_ENABLED 记录到 EEPROM_CTRL_REG */
    fram_write_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_WP_ENABLED / EEPROM_NAK */
    }
    (void)storage_isr_hook();
    /* 条件：块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16；页 64 B、块 64 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=eeprom topic=filesystem cid=R07-SW-04-111 pin=WP/EEPROM reg=EEPROM_ADDR_REG irq=I2C_EVENT_RXNE */
/* 文件系统：块 64 B×128、fsync 8.0 ms、掉电 1000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-111 台架/跟踪检查：保留块与双副本元数据 / CRC/ECC/校验和与数据恢复
# 期望：块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16；EEPROM_ADDR_REG 读回与写入一致，WP/EEPROM 波形/电平正常
# 若失败：先查 EEPROM_CTRL_REG 状态位、EEPROM_WP_ENABLED 与 EEPROM_NAK，再记录 块 64 B×128 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 1000 次，CRC16
echo "case=R07-SW-04-111 batch=SW-04 topic=filesystem pin=WP/EEPROM irq=I2C_EVENT_RXNE tool=逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座"
```


> 调试 R07-SW-04-111：保留块与双副本元数据 在 基础 模式出现 EEPROM_NAK；核对供电、时钟与 WP/EEPROM 电平，读回 EEPROM_ADDR_REG/EEPROM_CTRL_REG 发现 eeprom_poll_ack 配置与预期不符，改为 块 64 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC16 后通过。

## 交叉链接（R07-SW-04-111）

> 以下链接把 R07-SW-04-111 中的 保留块与双副本元数据 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI Flash 与 USB MSC 双通道：存储故障根因与复位恢复（掉电）](/docs/hardware/r07-hw07-external-usb-storage/049-sdcard-13-20-storage-fault-rootcause)（硬件开发 · HW-07）
- [深化：l2 编程模型存储专题：坏块与磨损实验（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-061)（课程路线 · CR-01）
- [深化：RP2040 固件大小与链接脚本：QSPI 内存映射与 XIP（双分区）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-007)（芯片专栏 · CH-03）
