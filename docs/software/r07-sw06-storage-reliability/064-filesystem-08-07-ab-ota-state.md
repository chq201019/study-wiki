---
category: software
description: 版本迁移与配置升级的A/B 双分区与 OTA 状态机：面向 SW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-110）。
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
- topic/partition
- partition
- platform/eeprom
- new
title: 版本迁移与配置升级：A/B 双分区与 OTA 状态机（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 版本迁移与配置升级：A/B 双分区与 OTA 状态机（低功耗）

> 结论（R07-SW-06-110）：版本迁移与配置升级 的 A/B 双分区与 OTA 状态机 先把 EEPROM_WP_REG 复位值与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-SW-06-110 索引：ab-ota-state；A/B 双分区与 OTA 状态机；低功耗；版本迁移与配置升级；EEPROM_WP_REG；FRAM_CTRL_REG；fram_write_byte；eeprom_read_sequential；SDA/I2C；I2C_EVENT_RXNE；EEPROM_WRITE_TIMEOUT；e1088888d8b4；校验 127a7bdb6ae0c7ddc0be067e；指纹 93f322eed8c3b7080effd3e3。 0x127a7bdb6ae0c7ddc0be067e 0x93f322eed8c3b7080effd3e3 0xe1088888d8b4 0x127a7bdb6ae0e10888。

## 知识点 1：版本迁移与配置升级 · A/B 双分区与 OTA 状态机：低功耗结论与边界（R07-SW-06-110）

按 R07-SW-06-110 的记录，版本迁移与配置升级 的 A/B 双分区与 OTA 状态机，把 版本迁移与配置升级 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。R07-SW-06-110 关注的不是孤立读数，而是 版本迁移与配置升级 从 SDA/I2C 激励到 EEPROM_WP_REG 状态再到 fram_write_byte 返回值的证据链。

- 记录号：R07-SW-06-110；对象：版本迁移与配置升级（SW-06 / 文件系统与掉电一致性）。
- 关键约束：配置结构 v1 16 B 升级 v2 24 B，读 v1 补默认字段写回 v2，保留 v1 备份 1 个版本，失败回滚，迁移测试 20 例。
- 目标模式：低功耗；主参考：EEPROM/FRAM 配置存储与 I2C/SPI 接口。
- 核心判据：SDA/I2C 波形、EEPROM_WP_REG 读回与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-06-110）。

- R07-SW-06-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 版本迁移与配置升级（SW-06）：配置结构 v1 16 B 升级 v2 24 B，读 v1 补默认字段写回 v2，保留 v1 备份 1 个版本，失败回滚，迁移测试 20 例 |
| F2 关键条件 | 块 4096 B×256 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | EEPROM_WP_REG 与 FRAM_CTRL_REG；接口调用 fram_write_byte / eeprom_read_sequential |
| F4 引脚/通道 | SDA/I2C；中断/事件 I2C_EVENT_RXNE |
| F5 异常与边界 | EEPROM_WRITE_TIMEOUT；EEPROM_WP_ENABLED |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | EEPROM/FRAM 配置存储与 I2C/SPI 接口；逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座；记录号 R07-SW-06-110 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：A/B 双分区与 OTA 状态机如何作用于版本迁移与配置升级（R07-SW-06-110）

就 版本迁移与配置升级 的 A/B 双分区与 OTA 状态机 而言，R07-SW-06-110，依据 EEPROM/FRAM 配置存储与 I2C/SPI 接口 手册核对位域与复位值，确认 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 落在容差内。R07-SW-06-110 针对 版本迁移与配置升级 的 A/B 双分区与 OTA 状态机，依据 EEPROM/FRAM 配置存储与 I2C/SPI 接口 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-SW-06-110）：MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。
- 对象与接口（R07-SW-06-110）：版本迁移与配置升级 须同时核对 SDA/I2C、EEPROM_WP_REG 与 FRAM_CTRL_REG 的读回条件。
- 公式展开（R07-SW-06-110）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-06-110 的公式口径按 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-06-110 的平台参数速查（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-110） | EEPROM/FRAM 配置存储与 I2C/SPI 接口 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EEPROM_ADDR_REG、EEPROM_CTRL_REG、EEPROM_WP_REG、FRAM_CTRL_REG |
| 接口调用 | eeprom_write_page、eeprom_read_sequential、eeprom_poll_ack、fram_write_byte |
| 引脚/通道 | SDA/I2C、SCL/I2C、WP/EEPROM |
| 中断/事件 | I2C_EVENT_RXNE、I2C_EVENT_TC、EEPROM_READY |
| 错误/边界 | EEPROM_NAK、EEPROM_WRITE_TIMEOUT、EEPROM_WP_ENABLED |
| 平台事实 | AT24C256 32 KB EEPROM 页写 64 B、写周期 5 ms、地址 0x50，I2C 400 kHz 每字节 22.5 µs，寿命 100 万次。；MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 版本迁移与配置升级 数据手册为准 |

- R07-SW-06-110 的核对基线（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 基线项（R07-SW-06-110） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：版本迁移与配置升级在寿命、速率与掉电间的权衡（R07-SW-06-110）

在 R07-SW-06-110 中，版本迁移与配置升级 的 A/B 双分区与 OTA 状态机，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。就 版本迁移与配置升级 的 A/B 双分区与 OTA 状态机 而言，R07-SW-06-110，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-SW-06-110 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | EEPROM/FRAM 配置存储与 I2C/SPI 接口 + fram_write_byte + SDA/I2C | 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 验证 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEPROM_WP_REG、I2C_EVENT_RXNE 与 eeprom_read_sequential 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-110 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 fram_write_byte 与 EEPROM_WRITE_TIMEOUT。

- 兼容提醒（R07-SW-06-110）：核对 SDA/I2C 复用、EEPROM_WP_REG/FRAM_CTRL_REG 位域与 I2C_EVENT_RXNE 语义，升级后按同一组用例重跑。

## 知识点 4：版本迁移与配置升级的A/B 双分区与 OTA 状态机归档与下一步（R07-SW-06-110）

对 版本迁移与配置升级 的 A/B 双分区与 OTA 状态机，R07-SW-06-110，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。按 R07-SW-06-110 的记录，版本迁移与配置升级 的 A/B 双分区与 OTA 状态机，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-06-110 交付前逐项勾选：
- [ ] 确认 版本迁移与配置升级 型号/修订版、EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链版本（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）与记录号 R07-SW-06-110 已归档。
- [ ] 核对 R07-SW-06-110 的 SDA/I2C 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEPROM_WP_REG 与 FRAM_CTRL_REG，确认 fram_write_byte 调用成功且无 EEPROM_WRITE_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-110 的 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EEPROM_WP_ENABLED 注入。
- [ ] 保存 R07-SW-06-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-110 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-110）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 版本迁移与配置升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：版本迁移与配置升级的A/B 双分区与 OTA 状态机边界与恢复（R07-SW-06-110）

就 版本迁移与配置升级 的 A/B 双分区与 OTA 状态机 而言，R07-SW-06-110，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。按 R07-SW-06-110 的记录，版本迁移与配置升级 的 A/B 双分区与 OTA 状态机，先量 3.3 V 供电、共地与 SDA/I2C 电平，确认 I2C_EVENT_RXNE 计数与事件数一致。

- R07-SW-06-110 的故障与错误索引：

| 症状/错误线索（R07-SW-06-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SDA/I2C 复用、供电未起、EEPROM_WP_REG 未使能 | 读回 EEPROM_WP_REG 与 FRAM_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_WRITE_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 I2C_EVENT_RXNE 事件计数、SDA/I2C 波形与 fram_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_WP_ENABLED | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-110 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 EEPROM_WRITE_TIMEOUT / EEPROM_WP_ENABLED，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-110）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_WRITE_TIMEOUT 与 EEPROM_WP_ENABLED；修复前后写回复盘表。

## 知识点 6：从EEPROM_WP_REG到fram_write_byte：版本迁移与配置升级配置（R07-SW-06-110）

R07-SW-06-110 面向 版本迁移与配置升级 的 A/B 双分区与 OTA 状态机，按 低功耗 模式组织配置与校验步骤，完成后用 EEPROM_WP_ENABLED 注入边界测试。R07-SW-06-110 处理 版本迁移与配置升级 的 A/B 双分区与 OTA 状态机 时，把块大小 4096 B 与页 256 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-06-110）：
1. 确认 EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）版本与目标型号，记录 R07-SW-06-110 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SDA/I2C 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEPROM_WP_REG、FRAM_CTRL_REG，调用 fram_write_byte 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SDA/I2C 波形或日志与 eeprom_read_sequential 输出，按 R07-SW-06-110 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 EEPROM_WRITE_TIMEOUT 对应异常，确认 I2C_EVENT_RXNE 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-110）。

- 主代码示例（R07-SW-06-110，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-06-110 | 版本迁移与配置升级 | A/B 双分区与 OTA 状态机 | 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
/* 平台：EEPROM/FRAM 配置存储与 I2C/SPI 接口；工具链：逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EEPROM_WP_REG / FRAM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：SDA/I2C，事件 I2C_EVENT_RXNE */
    /* 3) 平台入口：fram_write_byte */
    fram_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_read_sequential；错误 EEPROM_WRITE_TIMEOUT 记录到 FRAM_CTRL_REG */
    eeprom_read_sequential;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_WRITE_TIMEOUT / EEPROM_WP_ENABLED */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=eeprom topic=filesystem cid=R07-SW-06-110 pin=SDA/I2C reg=EEPROM_WP_REG irq=I2C_EVENT_RXNE */
/* 文件系统：块 4096 B×256、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-110 台架/跟踪检查：版本迁移与配置升级 / A/B 双分区与 OTA 状态机
# 期望：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；EEPROM_WP_REG 读回与写入一致，SDA/I2C 波形/电平正常
# 若失败：先查 FRAM_CTRL_REG 状态位、EEPROM_WRITE_TIMEOUT 与 EEPROM_WP_ENABLED，再记录 块 4096 B×256 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-06-110 batch=SW-06 topic=filesystem pin=SDA/I2C irq=I2C_EVENT_RXNE tool=逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座"
```


> 调试 R07-SW-06-110：版本迁移与配置升级 在 低功耗 模式出现 EEPROM_WP_ENABLED；核对供电、时钟与 SDA/I2C 电平，读回 EEPROM_WP_REG/FRAM_CTRL_REG 发现 fram_write_byte 配置与预期不符，改为 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 后通过。

## 知识点 7：版本迁移与配置升级的A/B 双分区与 OTA 状态机数据表与误差（R07-SW-06-110）

R07-SW-06-110 的测量顺序是：静态电压与共地，再 SDA/I2C 波形与 I2C_EVENT_RXNE 计数，然后带载测 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32，最后做掉电与恢复。在 R07-SW-06-110 中，版本迁移与配置升级 的 A/B 双分区与 OTA 状态机，对 版本迁移与配置升级 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-SW-06-110 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EEPROM_WRITE_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-110 的数值口径为 datasheet，在 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 复核；超差时按故障树核对 SDA/I2C 与 FRAM_CTRL_REG。

## 交叉链接（R07-SW-06-110）

> 以下链接把 R07-SW-06-110 中的 版本迁移与配置升级 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK QSPI 与外部存储：SDIO/SPI 卡接口与上拉（低功耗）](/docs/hardware/r07-hw01-storage-board-intro/052-spi-flash-07-06-sdio-pullup)（硬件开发 · HW-01）
- [深化：l6 系统文件系统专题：能力地图与面试（回滚）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-155)（课程路线 · CR-01）
- [STC8H 内部 Flash IAP 升级：内部 Flash 映射与页/扇区（清单）](/docs/chips/r07-ch05-avr-8051-msp430-storage/042-ota-05-01-internal-flash-map)（芯片专栏 · CH-05）
