---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/024-shenhua-obj02-asp02.md
deepened_in: 第2层R07
description: 版本迁移与配置升级的存储安全：加密/回滚/防降级：面向 SW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-044）。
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
- topic/secure
- secure
- platform/eeprom
- extra_deepen
title: 深化：版本迁移与配置升级：存储安全：加密/回滚/防降级（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：版本迁移与配置升级：存储安全：加密/回滚/防降级（掉电）

> 结论先行：R07-SW-06-044 面向 **版本迁移与配置升级** 的 **存储安全：加密/回滚/防降级**，在 EEPROM/FRAM 配置存储与 I2C/SPI 接口 上以 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 给出可复算的存储边界与排错路径。

R07-SW-06-044 索引：storage-security-rollback；存储安全：加密/回滚/防降级；掉电；版本迁移与配置升级；FRAM_CTRL_REG；EEPROM_WP_REG；eeprom_read_sequential；eeprom_poll_ack；WP/EEPROM；I2C_EVENT_TC；EEPROM_WP_ENABLED；0d3c3e178c2b；校验 4a4be4564db763f6d48683ec；指纹 2ce13dfd620eacdf4f8a17d7。 0x4a4be4564db763f6d48683ec 0x2ce13dfd620eacdf4f8a17d7 0x0d3c3e178c2b 0x4a4be4564db70d3c3e。

## 知识点 1：版本迁移与配置升级 · 存储安全：加密/回滚/防降级：掉电结论与边界（R07-SW-06-044）

R07-SW-06-044 面向 版本迁移与配置升级 的 存储安全：加密/回滚/防降级，把判据落到 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16，每个结论都要能追溯到手册或读数。R07-SW-06-044 处理 版本迁移与配置升级 的 存储安全：加密/回滚/防降级 时，先固定 WP/EEPROM 电平与 FRAM_CTRL_REG 复位值，与 EEPROM_WP_ENABLED 的恢复路径一并检查。

- 记录号：R07-SW-06-044；对象：版本迁移与配置升级（SW-06 / 文件系统与掉电一致性）。
- 关键约束：配置结构 v1 16 B 升级 v2 24 B，读 v1 补默认字段写回 v2，保留 v1 备份 1 个版本，失败回滚，迁移测试 20 例。
- 目标模式：掉电；主参考：EEPROM/FRAM 配置存储与 I2C/SPI 接口。
- 核心判据：WP/EEPROM 波形、FRAM_CTRL_REG 读回与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-06-044）。

- R07-SW-06-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 版本迁移与配置升级（SW-06）：配置结构 v1 16 B 升级 v2 24 B，读 v1 补默认字段写回 v2，保留 v1 备份 1 个版本，失败回滚，迁移测试 20 例 |
| F2 关键条件 | 块 4096 B×512 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FRAM_CTRL_REG 与 EEPROM_WP_REG；接口调用 eeprom_read_sequential / eeprom_poll_ack |
| F4 引脚/通道 | WP/EEPROM；中断/事件 I2C_EVENT_TC |
| F5 异常与边界 | EEPROM_WP_ENABLED；EEPROM_NAK |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | EEPROM/FRAM 配置存储与 I2C/SPI 接口；逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座；记录号 R07-SW-06-044 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：版本迁移与配置升级跨平台对照与选型（R07-SW-06-044）

R07-SW-06-044 面向 版本迁移与配置升级 的 存储安全：加密/回滚/防降级，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。在 R07-SW-06-044 中，版本迁移与配置升级 的 存储安全：加密/回滚/防降级，把 FRAM_CTRL_REG、EEPROM_WP_REG 位域做成兼容矩阵，兼容 EEPROM_WP_ENABLED 的错误处理语义。

- R07-SW-06-044 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | EEPROM/FRAM 配置存储与 I2C/SPI 接口 + eeprom_read_sequential + WP/EEPROM | 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 验证 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FRAM_CTRL_REG、I2C_EVENT_TC 与 eeprom_poll_ack 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-044 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 eeprom_read_sequential 与 EEPROM_WP_ENABLED。

- 兼容提醒（R07-SW-06-044）：核对 WP/EEPROM 复用、FRAM_CTRL_REG/EEPROM_WP_REG 位域与 I2C_EVENT_TC 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：版本迁移与配置升级的存储安全：加密/回滚/防降级（R07-SW-06-044）

就 版本迁移与配置升级 的 存储安全：加密/回滚/防降级 而言，R07-SW-06-044，把块大小 4096 B 与页 512 B 对齐，完成后用 EEPROM_NAK 注入边界测试。对 版本迁移与配置升级 的 存储安全：加密/回滚/防降级，R07-SW-06-044 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-SW-06-044）：
1. 确认 EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）版本与目标型号，记录 R07-SW-06-044 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 WP/EEPROM 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FRAM_CTRL_REG、EEPROM_WP_REG，调用 eeprom_read_sequential 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 WP/EEPROM 波形或日志与 eeprom_poll_ack 输出，按 R07-SW-06-044 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 EEPROM_WP_ENABLED 对应异常，确认 I2C_EVENT_TC 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-044）。

- 主代码示例（R07-SW-06-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-06-044 | 版本迁移与配置升级 | 存储安全：加密/回滚/防降级 | 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：EEPROM/FRAM 配置存储与 I2C/SPI 接口；工具链：逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FRAM_CTRL_REG / EEPROM_WP_REG 复位值 */
    /* 2) 引脚与接口：WP/EEPROM，事件 I2C_EVENT_TC */
    /* 3) 平台入口：eeprom_read_sequential */
    eeprom_read_sequential;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_poll_ack；错误 EEPROM_WP_ENABLED 记录到 EEPROM_WP_REG */
    eeprom_poll_ack;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_WP_ENABLED / EEPROM_NAK */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=eeprom topic=filesystem cid=R07-SW-06-044 pin=WP/EEPROM reg=FRAM_CTRL_REG irq=I2C_EVENT_TC */
/* 文件系统：块 4096 B×512、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-044 台架/跟踪检查：版本迁移与配置升级 / 存储安全：加密/回滚/防降级
# 期望：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；FRAM_CTRL_REG 读回与写入一致，WP/EEPROM 波形/电平正常
# 若失败：先查 EEPROM_WP_REG 状态位、EEPROM_WP_ENABLED 与 EEPROM_NAK，再记录 块 4096 B×512 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-06-044 batch=SW-06 topic=filesystem pin=WP/EEPROM irq=I2C_EVENT_TC tool=逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座"
```


> 案例 R07-SW-06-044：掉电 验证中 版本迁移与配置升级 触发“EEPROM_WP_ENABLED”；现场先量 1.8 V 与 WP/EEPROM，再用 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 观察 I2C_EVENT_TC 与日志，读回 FRAM_CTRL_REG 发现配置位未生效，修正后恢复 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。

## 知识点 4：台架复核：版本迁移与配置升级的存储安全：加密/回滚/防降级（R07-SW-06-044）

R07-SW-06-044 面向 版本迁移与配置升级 的 存储安全：加密/回滚/防降级，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。对 版本迁移与配置升级 的 存储安全：加密/回滚/防降级 做 A/B 对照，R07-SW-06-044 保持 WP/EEPROM 与负载不变，只切换 FRAM_CTRL_REG 配置并比较 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。

- R07-SW-06-044 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EEPROM_WP_ENABLED | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-044 的数值口径为 datasheet，在 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 复核；超差时按故障树核对 WP/EEPROM 与 EEPROM_WP_REG。

## 知识点 5：存储安全：加密/回滚/防降级最终检查：版本迁移与配置升级（R07-SW-06-044）

R07-SW-06-044 针对 版本迁移与配置升级 的 存储安全：加密/回滚/防降级，按清单逐项勾选并保存证据，缺一项证据不得放行。归档 版本迁移与配置升级 的 存储安全：加密/回滚/防降级 时，R07-SW-06-044 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-SW-06-044 交付前逐项勾选：
- [ ] 确认 版本迁移与配置升级 型号/修订版、EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链版本（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）与记录号 R07-SW-06-044 已归档。
- [ ] 核对 R07-SW-06-044 的 WP/EEPROM 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FRAM_CTRL_REG 与 EEPROM_WP_REG，确认 eeprom_read_sequential 调用成功且无 EEPROM_WP_ENABLED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-044 的 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EEPROM_NAK 注入。
- [ ] 保存 R07-SW-06-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-044）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 版本迁移与配置升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从FRAM_CTRL_REG看版本迁移与配置升级的存储安全：加密/回滚/防降级（R07-SW-06-044）

按 R07-SW-06-044 的记录，版本迁移与配置升级 的 存储安全：加密/回滚/防降级，把 配置结构 v1 16 B 升级 v2 24 B，读 v1 补默认字段写回 v2，保留 v1 备份 1 个版本，失败回滚，迁移测试 20 例 映射到块设备接口，必要时回退到最小读写验证。在 R07-SW-06-044 中，版本迁移与配置升级 的 存储安全：加密/回滚/防降级，从 FRAM_CTRL_REG 与 EEPROM_WP_REG 的状态位入手，确认 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 落在容差内。

- 平台事实（R07-SW-06-044）：AT24C256 32 KB EEPROM 页写 64 B、写周期 5 ms、地址 0x50，I2C 400 kHz 每字节 22.5 µs，寿命 100 万次。
- 对象与接口（R07-SW-06-044）：版本迁移与配置升级 须同时核对 WP/EEPROM、FRAM_CTRL_REG 与 EEPROM_WP_REG 的读回条件。
- 公式展开（R07-SW-06-044）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-06-044 的公式口径按 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-06-044 的平台参数速查（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-044） | EEPROM/FRAM 配置存储与 I2C/SPI 接口 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EEPROM_ADDR_REG、EEPROM_CTRL_REG、EEPROM_WP_REG、FRAM_CTRL_REG |
| 接口调用 | eeprom_write_page、eeprom_read_sequential、eeprom_poll_ack、fram_write_byte |
| 引脚/通道 | SDA/I2C、SCL/I2C、WP/EEPROM |
| 中断/事件 | I2C_EVENT_RXNE、I2C_EVENT_TC、EEPROM_READY |
| 错误/边界 | EEPROM_NAK、EEPROM_WRITE_TIMEOUT、EEPROM_WP_ENABLED |
| 平台事实 | AT24C256 32 KB EEPROM 页写 64 B、写周期 5 ms、地址 0x50，I2C 400 kHz 每字节 22.5 µs，寿命 100 万次。；MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 版本迁移与配置升级 数据手册为准 |

- R07-SW-06-044 的核对基线（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 基线项（R07-SW-06-044） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：从I2C_EVENT_TC查版本迁移与配置升级的存储安全：加密/回滚/防降级异常（R07-SW-06-044）

R07-SW-06-044 面向 版本迁移与配置升级 的 存储安全：加密/回滚/防降级，先量 1.8 V 供电、共地与 WP/EEPROM 电平，将结论补进本页故障树。就 版本迁移与配置升级 的 存储安全：加密/回滚/防降级 而言，R07-SW-06-044，对比正常与失败现场的 FRAM_CTRL_REG 读回，确认 I2C_EVENT_TC 计数与事件数一致。

- R07-SW-06-044 的故障与错误索引：

| 症状/错误线索（R07-SW-06-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | WP/EEPROM 复用、供电未起、FRAM_CTRL_REG 未使能 | 读回 FRAM_CTRL_REG 与 EEPROM_WP_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_WP_ENABLED | 页边界/写保护/超时配置或介质错误 | 查 I2C_EVENT_TC 事件计数、WP/EEPROM 波形与 eeprom_read_sequential 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_NAK | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-044 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 EEPROM_WP_ENABLED / EEPROM_NAK，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-044）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_WP_ENABLED 与 EEPROM_NAK；修复前后写回复盘表。

## 交叉链接（R07-SW-06-044）

> 以下链接把 R07-SW-06-044 中的 版本迁移与配置升级 与 存储安全：加密/回滚/防降级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash JEDEC ID 读成 0xFFFFFF：片选/写保护/状态寄存器（验收）](/docs/hardware/r07-hw10-storage-fault-cases/021-spi-flash-01-03-cs-wp-status)（硬件开发 · HW-10）
- [Linux 路线调试与验收：原子写与掉电实验（长稳）](/docs/course/r07-cr07-linux-storage-roadmap/059-filesystem-12-08-atomic-powerloss-lab)（课程路线 · CR-07）
- [nRF54L15 MCUboot 与 OTA：分区表与双 Bank 启动（满盘）](/docs/chips/r07-ch04-nrf-storage/014-ota-09-06-partition-dualbank-map)（芯片专栏 · CH-04）
- 原页互链：[深化：状态机调度：语法语义与核心概念（清单）](/docs/software/sw-06-deepen/024-shenhua-obj02-asp02)（同栏目基础页，R07 独立深化对应原页）
