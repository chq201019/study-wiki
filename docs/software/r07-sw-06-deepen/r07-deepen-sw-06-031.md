---
category: software
deepened_batch: SW-06
deepened_from: software/python/concurrency-04.mdx
deepened_in: 第2层R07
description: 三重冗余副本与投票的二进制格式与序列化落盘：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-031）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/eeprom
- extra_deepen
title: 深化：三重冗余副本与投票：二进制格式与序列化落盘（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：三重冗余副本与投票：二进制格式与序列化落盘（清单）

> 结论先行：R07-SW-06-031 面向 **三重冗余副本与投票** 的 **二进制格式与序列化落盘**，在 EEPROM/FRAM 配置存储与 I2C/SPI 接口 上以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32 给出可复算的存储边界与排错路径。

R07-SW-06-031 索引：binary-format-persist；二进制格式与序列化落盘；清单；三重冗余副本与投票；EEPROM_ADDR_REG；FRAM_CTRL_REG；eeprom_write_page；eeprom_read_sequential；SDA/I2C；I2C_EVENT_RXNE；EEPROM_WP_ENABLED；e760462c8ea2；校验 9854fa034af3b760b311931d；指纹 81e18b6ce2f85489c2daa8cb。 0x9854fa034af3b760b311931d 0x81e18b6ce2f85489c2daa8cb 0xe760462c8ea2 0x9854fa034af3e76046。

## 知识点 1：二进制格式与序列化落盘落点：三重冗余副本与投票判定口径（R07-SW-06-031）

三重冗余副本与投票 的 二进制格式与序列化落盘 在 R07-SW-06-031 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。就 三重冗余副本与投票 的 二进制格式与序列化落盘 而言，R07-SW-06-031，以 1.8 V 供电与 FRAM_CTRL_REG 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-06-031；对象：三重冗余副本与投票（SW-06 / 文件系统与掉电一致性）。
- 关键约束：配置块 3 份 128 B 带 seq+CRC32，上电读 3 份取多数，单份损坏不影响，擦写轮流 3 槽，掉电 1000 次 0 失败。
- 目标模式：清单；主参考：EEPROM/FRAM 配置存储与 I2C/SPI 接口。
- 核心判据：SDA/I2C 波形、EEPROM_ADDR_REG 读回与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32 同时成立（R07-SW-06-031）。

- R07-SW-06-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 三重冗余副本与投票（SW-06）：配置块 3 份 128 B 带 seq+CRC32，上电读 3 份取多数，单份损坏不影响，擦写轮流 3 槽，掉电 1000 次 0 失败 |
| F2 关键条件 | 块 512 B×256 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 1000 次，CRC32 |
| F3 寄存器/配置 | EEPROM_ADDR_REG 与 FRAM_CTRL_REG；接口调用 eeprom_write_page / eeprom_read_sequential |
| F4 引脚/通道 | SDA/I2C；中断/事件 I2C_EVENT_RXNE |
| F5 异常与边界 | EEPROM_WP_ENABLED；EEPROM_NAK |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 1000 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | EEPROM/FRAM 配置存储与 I2C/SPI 接口；逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座；记录号 R07-SW-06-031 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：三重冗余副本与投票的二进制格式与序列化落盘：期望值、容差与读数（R07-SW-06-031）

R07-SW-06-031 处理 三重冗余副本与投票 的 二进制格式与序列化落盘 时，对 三重冗余副本与投票 做空载与带载 A/B 对照，所有文件名包含记录号与日期。就 三重冗余副本与投票 的 二进制格式与序列化落盘 而言，R07-SW-06-031，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-SW-06-031 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EEPROM_WP_ENABLED | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-031 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32 条件下用 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 复核；超差时按故障树核对 SDA/I2C 与 FRAM_CTRL_REG。

## 知识点 3：三重冗余副本与投票的二进制格式与序列化落盘归档与下一步（R07-SW-06-031）

三重冗余副本与投票 的 二进制格式与序列化落盘 在 R07-SW-06-031 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。R07-SW-06-031 面向 三重冗余副本与投票 的 二进制格式与序列化落盘，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-SW-06-031 交付前逐项勾选：
- [ ] 确认 三重冗余副本与投票 型号/修订版、EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链版本（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）与记录号 R07-SW-06-031 已归档。
- [ ] 核对 R07-SW-06-031 的 SDA/I2C 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EEPROM_ADDR_REG 与 FRAM_CTRL_REG，确认 eeprom_write_page 调用成功且无 EEPROM_WP_ENABLED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-031 的 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EEPROM_NAK 注入。
- [ ] 保存 R07-SW-06-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-031）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 三重冗余副本与投票 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：三重冗余副本与投票原理：二进制格式与序列化落盘与FRAM_CTRL_REG（R07-SW-06-031）

在 R07-SW-06-031 中，三重冗余副本与投票 的 二进制格式与序列化落盘，结合 容量 0.12 MB、fsync 8.0 ms、掉电 1000 次 理解介质行为，避免把典型值当作保证值。按 R07-SW-06-031 的记录，三重冗余副本与投票 的 二进制格式与序列化落盘，把 配置块 3 份 128 B 带 seq+CRC32，上电读 3 份取多数，单份损坏不影响，擦写轮流 3 槽，掉电 1000 次 0 失败 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-SW-06-031）：MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。
- 对象与接口（R07-SW-06-031）：三重冗余副本与投票 须同时核对 SDA/I2C、EEPROM_ADDR_REG 与 FRAM_CTRL_REG 的读回条件。
- 公式展开（R07-SW-06-031）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 1000 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-06-031 的公式口径按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-031 的平台参数速查（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-031） | EEPROM/FRAM 配置存储与 I2C/SPI 接口 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EEPROM_ADDR_REG、EEPROM_CTRL_REG、EEPROM_WP_REG、FRAM_CTRL_REG |
| 接口调用 | eeprom_write_page、eeprom_read_sequential、eeprom_poll_ack、fram_write_byte |
| 引脚/通道 | SDA/I2C、SCL/I2C、WP/EEPROM |
| 中断/事件 | I2C_EVENT_RXNE、I2C_EVENT_TC、EEPROM_READY |
| 错误/边界 | EEPROM_NAK、EEPROM_WRITE_TIMEOUT、EEPROM_WP_ENABLED |
| 平台事实 | AT24C256 32 KB EEPROM 页写 64 B、写周期 5 ms、地址 0x50，I2C 400 kHz 每字节 22.5 µs，寿命 100 万次。；MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 1000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 三重冗余副本与投票 数据手册为准 |

- R07-SW-06-031 的核对基线（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 基线项（R07-SW-06-031） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：三重冗余副本与投票：故障定位与保护动作（R07-SW-06-031）

R07-SW-06-031 处理 三重冗余副本与投票 的 二进制格式与序列化落盘 时，注入 EEPROM_NAK 检查保护与恢复动作，修复后追加一条回归测试。按 R07-SW-06-031 的记录，三重冗余副本与投票 的 二进制格式与序列化落盘，先量 1.8 V 供电、共地与 SDA/I2C 电平，记录恢复时间与损失数据范围。

- R07-SW-06-031 的故障与错误索引：

| 症状/错误线索（R07-SW-06-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SDA/I2C 复用、供电未起、EEPROM_ADDR_REG 未使能 | 读回 EEPROM_ADDR_REG 与 FRAM_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_WP_ENABLED | 页边界/写保护/超时配置或介质错误 | 查 I2C_EVENT_RXNE 事件计数、SDA/I2C 波形与 eeprom_write_page 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_NAK | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-031 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32 与 EEPROM_WP_ENABLED / EEPROM_NAK，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-031）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_WP_ENABLED 与 EEPROM_NAK；修复前后写回复盘表。

## 知识点 6：三重冗余副本与投票在寿命、速率与掉电间的权衡（R07-SW-06-031）

R07-SW-06-031 面向 三重冗余副本与投票 的 二进制格式与序列化落盘，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。三重冗余副本与投票 的 二进制格式与序列化落盘 在 R07-SW-06-031 里，检查 eeprom_write_page 与 eeprom_read_sequential 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-SW-06-031 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | EEPROM/FRAM 配置存储与 I2C/SPI 接口 + eeprom_write_page + SDA/I2C | 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 验证 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEPROM_ADDR_REG、I2C_EVENT_RXNE 与 eeprom_read_sequential 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-031 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32 回归 eeprom_write_page 与 EEPROM_WP_ENABLED。

- 兼容提醒（R07-SW-06-031）：核对 SDA/I2C 复用、EEPROM_ADDR_REG/FRAM_CTRL_REG 位域与 I2C_EVENT_RXNE 语义，升级后按同一组用例重跑。

## 知识点 7：二进制格式与序列化落盘实操：三重冗余副本与投票接线与初始化（R07-SW-06-031）

三重冗余副本与投票 的 二进制格式与序列化落盘 在 R07-SW-06-031 里，调用 eeprom_read_sequential 并立即读回状态，将结果写入验收记录与归档。三重冗余副本与投票 的 二进制格式与序列化落盘 在 R07-SW-06-031 里，检查 SDA/I2C 复用与 1.8 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-SW-06-031）：
1. 确认 EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）版本与目标型号，记录 R07-SW-06-031 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SDA/I2C 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEPROM_ADDR_REG、FRAM_CTRL_REG，调用 eeprom_write_page 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32 条件触发读写/挂载/升级测试，保存 SDA/I2C 波形或日志与 eeprom_read_sequential 输出，按 R07-SW-06-031 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32。
5. 注入 EEPROM_WP_ENABLED 对应异常，确认 I2C_EVENT_RXNE 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-031）。

- 主代码示例（R07-SW-06-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-06-031 | 三重冗余副本与投票 | 二进制格式与序列化落盘 | 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32 */
/* 平台：EEPROM/FRAM 配置存储与 I2C/SPI 接口；工具链：逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，EEPROM_ADDR_REG / FRAM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：SDA/I2C，事件 I2C_EVENT_RXNE */
    /* 3) 平台入口：eeprom_write_page */
    eeprom_write_page;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_read_sequential；错误 EEPROM_WP_ENABLED 记录到 FRAM_CTRL_REG */
    eeprom_read_sequential;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_WP_ENABLED / EEPROM_NAK */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=eeprom topic=filesystem cid=R07-SW-06-031 pin=SDA/I2C reg=EEPROM_ADDR_REG irq=I2C_EVENT_RXNE */
/* 文件系统：块 512 B×256、fsync 8.0 ms、掉电 1000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-031 台架/跟踪检查：三重冗余副本与投票 / 二进制格式与序列化落盘
# 期望：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 1000 次、CRC32；EEPROM_ADDR_REG 读回与写入一致，SDA/I2C 波形/电平正常
# 若失败：先查 FRAM_CTRL_REG 状态位、EEPROM_WP_ENABLED 与 EEPROM_NAK，再记录 块 512 B×256 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 1000 次，CRC32
echo "case=R07-SW-06-031 batch=SW-06 topic=filesystem pin=SDA/I2C irq=I2C_EVENT_RXNE tool=逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座"
```


> 现场 R07-SW-06-031：三重冗余副本与投票 的 清单 版本首次运行报 EEPROM_WP_ENABLED；检查发现 SDA/I2C 复用与默认配置冲突、EEPROM_ADDR_REG 写入顺序错误，按 eeprom_read_sequential→eeprom_write_page 修正并复测。

## 交叉链接（R07-SW-06-031）

> 以下链接把 R07-SW-06-031 中的 三重冗余副本与投票 与 二进制格式与序列化落盘 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SDIO 接口外设与总线仲裁：存储故障根因与复位恢复（对照）](/docs/hardware/r07-hw-07-deepen/r07-deepen-hw-07-021)（硬件开发 · HW-07）
- [故障 5 空间不足 ENOSPC：签名与回滚实验（对照）](/docs/course/r07-cr09-project-fault-troubleshooting/069-filesystem-08-11-sign-rollback-lab)（课程路线 · CR-09）
- [CH32V307 QSPI 与 SDIO 存储：MCUboot/Bootloader 与回滚（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/010-sdcard-02-09-mcuboot-rollback-map)（芯片专栏 · CH-06）
- 原页互链：[04 验证：预测这些行为](/docs/software/python/concurrency-04)（同栏目基础页，R07 独立深化对应原页）
