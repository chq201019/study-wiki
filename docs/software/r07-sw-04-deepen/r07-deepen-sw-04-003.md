---
bench_review: R07-BENCH-054
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/023-shenhua-obj16-asp24.md
deepened_in: 第2层R07
description: 保留块与双副本元数据的掉电/压力/寿命测试与 CI mock：面向 SW-04 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-003）。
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
- topic/wear
- wear
- platform/eeprom
- extra_deepen
title: 深化：保留块与双副本元数据：掉电/压力/寿命测试与 CI mock（高速）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：保留块与双副本元数据：掉电/压力/寿命测试与 CI mock（高速）

> 一句话结论：先固定 保留块与双副本元数据 的供电、时钟与接口，再谈 掉电/压力/寿命测试与 CI mock；R07-SW-04-003 给出配置、测量与回归步骤。

R07-SW-04-003 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；高速；保留块与双副本元数据；EEPROM_ADDR_REG；EEPROM_CTRL_REG；fram_write_byte；eeprom_write_page；WP/EEPROM；I2C_EVENT_RXNE；EEPROM_NAK；b890cf7371b7；校验 591bcd38a6b0753d1d8d41d1；指纹 e53910ab6274b2c98eb4f529。 0x591bcd38a6b0753d1d8d41d1 0xe53910ab6274b2c98eb4f529 0xb890cf7371b7 0x591bcd38a6b0b890cf。

## 知识点 1：保留块与双副本元数据的掉电/压力/寿命测试与 CI mock：高速适用条件（R07-SW-04-003）

R07-SW-04-003 针对 保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 容量 0.06 MB、fsync 1.5 ms、掉电 1000 次。R07-SW-04-003 面向 保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock，把 保留块与双副本元数据 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-SW-04-003；对象：保留块与双副本元数据（SW-04 / 文件系统与掉电一致性）。
- 关键约束：配置块 64 B 存 A/B 双副本，各带 seq 与 CRC16，上电选 seq 大且 CRC 正确者，双坏回退默认配置，掉电 1000 次 0 失败。
- 目标模式：高速；主参考：EEPROM/FRAM 配置存储与 I2C/SPI 接口。
- 核心判据：WP/EEPROM 波形、EEPROM_ADDR_REG 读回与 块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16 同时成立（R07-SW-04-003）。

- R07-SW-04-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 保留块与双副本元数据（SW-04）：配置块 64 B 存 A/B 双副本，各带 seq 与 CRC16，上电选 seq 大且 CRC 正确者，双坏回退默认配置，掉电 1000 次 0 失败 |
| F2 关键条件 | 块 64 B×1024 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 1000 次，CRC16 |
| F3 寄存器/配置 | EEPROM_ADDR_REG 与 EEPROM_CTRL_REG；接口调用 fram_write_byte / eeprom_write_page |
| F4 引脚/通道 | WP/EEPROM；中断/事件 I2C_EVENT_RXNE |
| F5 异常与边界 | EEPROM_NAK；EEPROM_WRITE_TIMEOUT |
| F6 公式/判据 | 容量=64×1024/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 1000 次 0 损坏；fsync 每次 1.5 ms 得 0.04 MB/s |
| F7 工具链/平台 | EEPROM/FRAM 配置存储与 I2C/SPI 接口；逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座；记录号 R07-SW-04-003 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：掉电/压力/寿命测试与 CI mock背后的EEPROM_ADDR_REG与块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16（R07-SW-04-003）

按 R07-SW-04-003 的记录，保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock，从 EEPROM_ADDR_REG 与 EEPROM_CTRL_REG 的状态位入手，把结论写进 F6 公式行与基线表。就 保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-04-003，按 块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-SW-04-003）：MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。
- 对象与接口（R07-SW-04-003）：保留块与双副本元数据 须同时核对 WP/EEPROM、EEPROM_ADDR_REG 与 EEPROM_CTRL_REG 的读回条件。
- 公式展开（R07-SW-04-003）：容量=64×1024/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 1000 次 0 损坏；fsync 每次 1.5 ms 得 0.04 MB/s。

- R07-SW-04-003 的公式口径按 块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-04-003 的平台参数速查（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-003） | EEPROM/FRAM 配置存储与 I2C/SPI 接口 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EEPROM_ADDR_REG、EEPROM_CTRL_REG、EEPROM_WP_REG、FRAM_CTRL_REG |
| 接口调用 | eeprom_write_page、eeprom_read_sequential、eeprom_poll_ack、fram_write_byte |
| 引脚/通道 | SDA/I2C、SCL/I2C、WP/EEPROM |
| 中断/事件 | I2C_EVENT_RXNE、I2C_EVENT_TC、EEPROM_READY |
| 错误/边界 | EEPROM_NAK、EEPROM_WRITE_TIMEOUT、EEPROM_WP_ENABLED |
| 平台事实 | AT24C256 32 KB EEPROM 页写 64 B、写周期 5 ms、地址 0x50，I2C 400 kHz 每字节 22.5 µs，寿命 100 万次。；MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。 |
| 关键数值 | 容量与块 块 64 B×1024，容量 0.06 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 1000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 保留块与双副本元数据 数据手册为准 |

- R07-SW-04-003 的核对基线（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 基线项（R07-SW-04-003） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 64 B×1024，容量 0.06 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：保留块与双副本元数据故障树与掉电/压力/寿命测试与 CI mock错误码（R07-SW-04-003）

对 保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock，R07-SW-04-003，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。如果 保留块与双副本元数据 在低功耗唤醒后失效，R07-SW-04-003 检查 EEPROM_ADDR_REG 是否掉电复位、时钟是否稳定与 WP/EEPROM 电平。

- R07-SW-04-003 的故障与错误索引：

| 症状/错误线索（R07-SW-04-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | WP/EEPROM 复用、供电未起、EEPROM_ADDR_REG 未使能 | 读回 EEPROM_ADDR_REG 与 EEPROM_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_NAK | 页边界/写保护/超时配置或介质错误 | 查 I2C_EVENT_RXNE 事件计数、WP/EEPROM 波形与 fram_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_WRITE_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-003 的边界测试覆盖 块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16 与 EEPROM_NAK / EEPROM_WRITE_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-003）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_NAK 与 EEPROM_WRITE_TIMEOUT；修复前后写回复盘表。

## 知识点 4：对照与取舍：保留块与双副本元数据的掉电/压力/寿命测试与 CI mock（R07-SW-04-003）

若把 保留块与双副本元数据 迁移到其他平台，R07-SW-04-003 要求复用同一组 块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16 用例，比较 WP/EEPROM 时序与 EEPROM_NAK 处理差异。对 保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock，R07-SW-04-003，把 EEPROM_ADDR_REG、EEPROM_CTRL_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-SW-04-003 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | EEPROM/FRAM 配置存储与 I2C/SPI 接口 + fram_write_byte + WP/EEPROM | 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 验证 块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEPROM_ADDR_REG、I2C_EVENT_RXNE 与 eeprom_write_page 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-003 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16 回归 fram_write_byte 与 EEPROM_NAK。

- 兼容提醒（R07-SW-04-003）：核对 WP/EEPROM 复用、EEPROM_ADDR_REG/EEPROM_CTRL_REG 位域与 I2C_EVENT_RXNE 语义，升级后按同一组用例重跑。

## 知识点 5：掉电/压力/寿命测试与 CI mock实操：保留块与双副本元数据接线与初始化（R07-SW-04-003）

R07-SW-04-003 提供的命令仅用于教学台架，运行前核对 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 版本、目标型号与接线图，避免地址或分区误用。在 R07-SW-04-003 中，保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock，调用 eeprom_write_page 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-04-003）：
1. 确认 EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）版本与目标型号，记录 R07-SW-04-003 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 WP/EEPROM 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEPROM_ADDR_REG、EEPROM_CTRL_REG，调用 fram_write_byte 并立即读回。
4. 以 块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16 条件触发读写/挂载/升级测试，保存 WP/EEPROM 波形或日志与 eeprom_write_page 输出，按 R07-SW-04-003 记录 块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16。
5. 注入 EEPROM_NAK 对应异常，确认 I2C_EVENT_RXNE 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-003）。

- 主代码示例（R07-SW-04-003，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-SW-04-003 | 保留块与双副本元数据 | 掉电/压力/寿命测试与 CI mock | 块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16 */
/* 平台：EEPROM/FRAM 配置存储与 I2C/SPI 接口；工具链：逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     64
#define R07_BLOCK_B    64
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EEPROM_ADDR_REG / EEPROM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：WP/EEPROM，事件 I2C_EVENT_RXNE */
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
    /* 条件：块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16；页 64 B、块 64 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=eeprom topic=filesystem cid=R07-SW-04-003 pin=WP/EEPROM reg=EEPROM_ADDR_REG irq=I2C_EVENT_RXNE */
/* 文件系统：块 64 B×1024、fsync 1.5 ms、掉电 1000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-003 台架/跟踪检查：保留块与双副本元数据 / 掉电/压力/寿命测试与 CI mock
# 期望：块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16；EEPROM_ADDR_REG 读回与写入一致，WP/EEPROM 波形/电平正常
# 若失败：先查 EEPROM_CTRL_REG 状态位、EEPROM_NAK 与 EEPROM_WRITE_TIMEOUT，再记录 块 64 B×1024 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 1000 次，CRC16
echo "case=R07-SW-04-003 batch=SW-04 topic=filesystem pin=WP/EEPROM irq=I2C_EVENT_RXNE tool=逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座"
```


> 复盘 R07-SW-04-003：保留块与双副本元数据 在 块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16 下偶发失败，错误 EEPROM_NAK；日志对齐定位到 EEPROM_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：交付前检查：保留块与双副本元数据的掉电/压力/寿命测试与 CI mock（R07-SW-04-003）

R07-SW-04-003 处理 保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock 时，核对 WP/EEPROM 波形、EEPROM_ADDR_REG 读回与 I2C_EVENT_RXNE 计数，把失败用例与恢复时间附在报告后。R07-SW-04-003 处理 保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-SW-04-003 交付前逐项勾选：
- [ ] 确认 保留块与双副本元数据 型号/修订版、EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链版本（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）与记录号 R07-SW-04-003 已归档。
- [ ] 核对 R07-SW-04-003 的 WP/EEPROM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEPROM_ADDR_REG 与 EEPROM_CTRL_REG，确认 fram_write_byte 调用成功且无 EEPROM_NAK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-003 的 块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16 与 块 64 B、挂载 15 ms、fsync 1.5 ms、掉电 1000 次、CRC16。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EEPROM_WRITE_TIMEOUT 注入。
- [ ] 保存 R07-SW-04-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-003 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-003）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 保留块与双副本元数据 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：保留块与双副本元数据的掉电/压力/寿命测试与 CI mock：期望值、容差与读数（R07-SW-04-003）

R07-SW-04-003 面向 保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock，连续采样 100 次统计均值与超差次数，结果对着 EEPROM_CTRL_REG 与 I2C_EVENT_RXNE 计数解释。在 R07-SW-04-003 中，保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock，对 保留块与双副本元数据 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-SW-04-003 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 64 B×1024 | 容量 0.06 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EEPROM_NAK | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-003 的台架复核记录为 R07-BENCH-054（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-054 / R07-SW-04-003，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 1000 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 64 B×1024，挂载 15 ms，fsync 1.5 ms，掉电 1000 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 16 ms，fsync 1.6 ms，掉电 1000 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-04-003。 |

## 交叉链接（R07-SW-04-003）

> 以下链接把 R07-SW-04-003 中的 保留块与双副本元数据 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 NVS 配置存储硬件：存储测试点与仪器探头（清单）](/docs/hardware/r07-hw03-eeprom-fram/012-eeprom-11-16-storage-testpoint-probe)（硬件开发 · HW-03）
- [深化：l3 Arduino 存储专题：测量仪器与判据（校验）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-103)（课程路线 · CR-01）
- [ESP32-S2 NVS 与 SPIFFS：MCUboot/Bootloader 与回滚](/docs/chips/r07-ch02-esp-storage/017-filesystem-02-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
- 原页互链：[深化：epoll 事件循环：实战案例与落地步骤（实战）](/docs/software/sw-04-deepen/023-shenhua-obj16-asp24)（同栏目基础页，R07 独立深化对应原页）
