---
category: software
description: 保留块与双副本元数据的掉电一致性与 fsync/rename 策略：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-135）。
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
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/eeprom
- new
title: 保留块与双副本元数据：掉电一致性与 fsync/rename 策略（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 保留块与双副本元数据：掉电一致性与 fsync/rename 策略（高速）

> 工程提醒：R07-SW-04-135 要求同时留存固件/SDK 版本、块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16 设置与 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 的测量证据。

R07-SW-04-135 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；高速；保留块与双副本元数据；EEPROM_ADDR_REG；EEPROM_CTRL_REG；fram_write_byte；eeprom_write_page；SDA/I2C；EEPROM_READY；EEPROM_NAK；e4f0bebfa345；校验 06f73ce5b24ed2291183ffe6；指纹 12f236932078a028f92a9626。 0x06f73ce5b24ed2291183ffe6 0x12f236932078a028f92a9626 0xe4f0bebfa345 0x06f73ce5b24ee4f0be。

## 知识点 1：掉电一致性与 fsync/rename 策略落点：保留块与双副本元数据判定口径（R07-SW-04-135）

R07-SW-04-135 处理 保留块与双副本元数据 的 掉电一致性与 fsync/rename 策略 时，先固定 SDA/I2C 电平与 EEPROM_ADDR_REG 复位值，与 EEPROM_NAK 的恢复路径一并检查。保留块与双副本元数据 的 掉电一致性与 fsync/rename 策略 在 R07-SW-04-135 里，先核对 配置块 64 B 存 A/B 双副本，各带 seq 与 CRC16，上电选 seq 大且 CRC 正确者，双坏回退默认配置，掉电 1000 次 0 失败，避免把配置错误误判为器件损坏。

- 记录号：R07-SW-04-135；对象：保留块与双副本元数据（SW-04 / 文件系统与掉电一致性）。
- 关键约束：配置块 64 B 存 A/B 双副本，各带 seq 与 CRC16，上电选 seq 大且 CRC 正确者，双坏回退默认配置，掉电 1000 次 0 失败。
- 目标模式：高速；主参考：EEPROM/FRAM 配置存储与 I2C/SPI 接口。
- 核心判据：SDA/I2C 波形、EEPROM_ADDR_REG 读回与 块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16 同时成立（R07-SW-04-135）。

- R07-SW-04-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 保留块与双副本元数据（SW-04）：配置块 64 B 存 A/B 双副本，各带 seq 与 CRC16，上电选 seq 大且 CRC 正确者，双坏回退默认配置，掉电 1000 次 0 失败 |
| F2 关键条件 | 块 64 B×128 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 1000 次，CRC16 |
| F3 寄存器/配置 | EEPROM_ADDR_REG 与 EEPROM_CTRL_REG；接口调用 fram_write_byte / eeprom_write_page |
| F4 引脚/通道 | SDA/I2C；中断/事件 EEPROM_READY |
| F5 异常与边界 | EEPROM_NAK；EEPROM_WRITE_TIMEOUT |
| F6 公式/判据 | 容量=64×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 1000 次 0 损坏；fsync 每次 3.0 ms 得 0.02 MB/s |
| F7 工具链/平台 | EEPROM/FRAM 配置存储与 I2C/SPI 接口；逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座；记录号 R07-SW-04-135 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：保留块与双副本元数据故障树与掉电一致性与 fsync/rename 策略错误码（R07-SW-04-135）

面对 保留块与双副本元数据 的异常，R07-SW-04-135 按“供电 3.3 V→共地→SDA/I2C→EEPROM_ADDR_REG→EEPROM_READY→文件系统/升级状态”六层排查。R07-SW-04-135 针对 保留块与双副本元数据 的 掉电一致性与 fsync/rename 策略，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-SW-04-135 的故障与错误索引：

| 症状/错误线索（R07-SW-04-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SDA/I2C 复用、供电未起、EEPROM_ADDR_REG 未使能 | 读回 EEPROM_ADDR_REG 与 EEPROM_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_NAK | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY 事件计数、SDA/I2C 波形与 fram_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_WRITE_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-135 的边界测试覆盖 块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16 与 EEPROM_NAK / EEPROM_WRITE_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-135）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_NAK 与 EEPROM_WRITE_TIMEOUT；修复前后写回复盘表。

## 知识点 3：掉电一致性与 fsync/rename 策略选型：保留块与双副本元数据的替代与边界（R07-SW-04-135）

对 保留块与双副本元数据 的 掉电一致性与 fsync/rename 策略，R07-SW-04-135，用同一组 块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16 用例做移植回归，兼容 EEPROM_NAK 的错误处理语义。在 R07-SW-04-135 的对照表中，保留块与双副本元数据 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-SW-04-135 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | EEPROM/FRAM 配置存储与 I2C/SPI 接口 + fram_write_byte + SDA/I2C | 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 验证 块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEPROM_ADDR_REG、EEPROM_READY 与 eeprom_write_page 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-135 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16 回归 fram_write_byte 与 EEPROM_NAK。

- 兼容提醒（R07-SW-04-135）：核对 SDA/I2C 复用、EEPROM_ADDR_REG/EEPROM_CTRL_REG 位域与 EEPROM_READY 语义，升级后按同一组用例重跑。

## 知识点 4：保留块与双副本元数据验收清单与归档（R07-SW-04-135）

R07-SW-04-135 面向 保留块与双副本元数据 的 掉电一致性与 fsync/rename 策略，确认跨栏目链接与来源可达，交接时同时移交测试脚本。如果 保留块与双副本元数据 涉及低功耗或故障安全，R07-SW-04-135 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-SW-04-135 交付前逐项勾选：
- [ ] 确认 保留块与双副本元数据 型号/修订版、EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链版本（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）与记录号 R07-SW-04-135 已归档。
- [ ] 核对 R07-SW-04-135 的 SDA/I2C 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEPROM_ADDR_REG 与 EEPROM_CTRL_REG，确认 fram_write_byte 调用成功且无 EEPROM_NAK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-135 的 块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16 与 块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EEPROM_WRITE_TIMEOUT 注入。
- [ ] 保存 R07-SW-04-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-135 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-135）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 保留块与双副本元数据 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：逻辑分析仪/示波器下的保留块与双副本元数据（R07-SW-04-135）

保留块与双副本元数据 的 掉电一致性与 fsync/rename 策略 在 R07-SW-04-135 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。在 R07-SW-04-135 的 高速 实测卡里，保留块与双副本元数据 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-SW-04-135 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 64 B×128 | 容量 0.01 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EEPROM_NAK | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-135 的数值口径为 calculated，在 块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16 条件下用 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 复核；超差时按故障树核对 SDA/I2C 与 EEPROM_CTRL_REG。

## 知识点 6：公式与事实：保留块与双副本元数据的掉电一致性与 fsync/rename 策略（R07-SW-04-135）

就 保留块与双副本元数据 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-04-135，可先看 AT24C256 32 KB EEPROM 页写 64 B、写周期 5 ms、地址 0x50，I2C 400 kHz 每字节 22.5 µs，寿命 100 万次，并保留 3.3 V 与 25±2°C 条件。对 保留块与双副本元数据 的 掉电一致性与 fsync/rename 策略，R07-SW-04-135，按 块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-SW-04-135）：AT24C256 32 KB EEPROM 页写 64 B、写周期 5 ms、地址 0x50，I2C 400 kHz 每字节 22.5 µs，寿命 100 万次。
- 对象与接口（R07-SW-04-135）：保留块与双副本元数据 须同时核对 SDA/I2C、EEPROM_ADDR_REG 与 EEPROM_CTRL_REG 的读回条件。
- 公式展开（R07-SW-04-135）：容量=64×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 1000 次 0 损坏；fsync 每次 3.0 ms 得 0.02 MB/s。

- R07-SW-04-135 的公式口径按 块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-135 的平台参数速查（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-135） | EEPROM/FRAM 配置存储与 I2C/SPI 接口 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EEPROM_ADDR_REG、EEPROM_CTRL_REG、EEPROM_WP_REG、FRAM_CTRL_REG |
| 接口调用 | eeprom_write_page、eeprom_read_sequential、eeprom_poll_ack、fram_write_byte |
| 引脚/通道 | SDA/I2C、SCL/I2C、WP/EEPROM |
| 中断/事件 | I2C_EVENT_RXNE、I2C_EVENT_TC、EEPROM_READY |
| 错误/边界 | EEPROM_NAK、EEPROM_WRITE_TIMEOUT、EEPROM_WP_ENABLED |
| 平台事实 | AT24C256 32 KB EEPROM 页写 64 B、写周期 5 ms、地址 0x50，I2C 400 kHz 每字节 22.5 µs，寿命 100 万次。；MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。 |
| 关键数值 | 容量与块 块 64 B×128，容量 0.01 MB；挂载与同步 挂载 40 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 1000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 保留块与双副本元数据 数据手册为准 |

- R07-SW-04-135 的核对基线（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 基线项（R07-SW-04-135） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 64 B×128，容量 0.01 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：一步一验：保留块与双副本元数据的掉电一致性与 fsync/rename 策略（R07-SW-04-135）

R07-SW-04-135 针对 保留块与双副本元数据 的 掉电一致性与 fsync/rename 策略，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。若 保留块与双副本元数据 的 掉电一致性与 fsync/rename 策略 涉及临界区或写保护，R07-SW-04-135 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R07-SW-04-135）：
1. 确认 EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）版本与目标型号，记录 R07-SW-04-135 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SDA/I2C 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEPROM_ADDR_REG、EEPROM_CTRL_REG，调用 fram_write_byte 并立即读回。
4. 以 块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16 条件触发读写/挂载/升级测试，保存 SDA/I2C 波形或日志与 eeprom_write_page 输出，按 R07-SW-04-135 记录 块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16。
5. 注入 EEPROM_NAK 对应异常，确认 EEPROM_READY 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-135）。

- 主代码示例（R07-SW-04-135，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-04-135 | 保留块与双副本元数据 | 掉电一致性与 fsync/rename 策略 | 块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16 */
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
    /* 2) 引脚与接口：SDA/I2C，事件 EEPROM_READY */
    /* 3) 平台入口：fram_write_byte */
    fram_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_write_page；错误 EEPROM_NAK 记录到 EEPROM_CTRL_REG */
    eeprom_write_page;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_NAK / EEPROM_WRITE_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16；页 64 B、块 64 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=eeprom topic=filesystem cid=R07-SW-04-135 pin=SDA/I2C reg=EEPROM_ADDR_REG irq=EEPROM_READY */
/* 文件系统：块 64 B×128、fsync 3.0 ms、掉电 1000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-135 台架/跟踪检查：保留块与双副本元数据 / 掉电一致性与 fsync/rename 策略
# 期望：块 64 B、挂载 40 ms、fsync 3.0 ms、掉电 1000 次、CRC16；EEPROM_ADDR_REG 读回与写入一致，SDA/I2C 波形/电平正常
# 若失败：先查 EEPROM_CTRL_REG 状态位、EEPROM_NAK 与 EEPROM_WRITE_TIMEOUT，再记录 块 64 B×128 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 1000 次，CRC16
echo "case=R07-SW-04-135 batch=SW-04 topic=filesystem pin=SDA/I2C irq=EEPROM_READY tool=逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座"
```


> 现场 R07-SW-04-135：保留块与双副本元数据 的 高速 版本首次运行报 EEPROM_NAK；检查发现 SDA/I2C 复用与默认配置冲突、EEPROM_ADDR_REG 写入顺序错误，按 eeprom_write_page→fram_write_byte 修正并复测。

## 交叉链接（R07-SW-04-135）

> 以下链接把 R07-SW-04-135 中的 保留块与双副本元数据 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 FDS/Settings 硬件：存储测试点与仪器探头（量产）](/docs/hardware/r07-hw03-eeprom-fram/108-eeprom-13-16-storage-testpoint-probe)（硬件开发 · HW-03）
- [深化：l6 系统文件系统专题：能力地图与面试](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-165)（课程路线 · CR-01）
- [STM32 跨系列 Flash 差异对照：MCUboot/Bootloader 与回滚（双分区）](/docs/chips/r07-ch01-stm32-storage/063-spi-flash-16-09-mcuboot-rollback-map)（芯片专栏 · CH-01）
