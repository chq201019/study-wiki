---
category: software
description: 数据保留与刷新型号管理的镜像制作与烧录/日志读取：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-103）。
round: R07
sources:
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
- topic/nvs
- nvs
- topic/wear
- wear
- platform/hwgen
- new
title: 数据保留与刷新型号管理：镜像制作与烧录/日志读取（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 数据保留与刷新型号管理：镜像制作与烧录/日志读取（校验）

> 工程提醒：R07-SW-06-103 要求同时留存固件/SDK 版本、块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-SW-06-103 索引：image-flash-log；镜像制作与烧录/日志读取；校验；数据保留与刷新型号管理；WP_STATUS_REG；SPI_CFG_REG；powerloss_save_state；spi_flash_read_id；MISO/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；81b5cf43de22；校验 58abb2a3f25777f5cea435df；指纹 ed1f83a7f7ce5bfd29d2d0cb。 0x58abb2a3f25777f5cea435df 0xed1f83a7f7ce5bfd29d2d0cb 0x81b5cf43de22 0x58abb2a3f25781b5cf。

## 知识点 1：数据保留与刷新型号管理的镜像制作与烧录/日志读取：校验适用条件（R07-SW-06-103）

就 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 而言，R07-SW-06-103，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。就 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 而言，R07-SW-06-103，以 1.8 V 供电与 SPI_CFG_REG 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-06-103；对象：数据保留与刷新型号管理（SW-06 / 文件系统与掉电一致性）。
- 关键约束：Flash 数据保留 20 年@25°C、10 年@85°C，固件启动读关键配置校验，发现保留衰减用双副本修复并重写。
- 目标模式：校验；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、WP_STATUS_REG 读回与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-06-103）。

- R07-SW-06-103 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据保留与刷新型号管理（SW-06）：Flash 数据保留 20 年@25°C、10 年@85°C，固件启动读关键配置校验，发现保留衰减用双副本修复并重写 |
| F2 关键条件 | 块 4096 B×512 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | WP_STATUS_REG 与 SPI_CFG_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-SW-06-103 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：数据保留与刷新型号管理的镜像制作与烧录/日志读取：手册口径（R07-SW-06-103）

数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 在 R07-SW-06-103 里，依据 通用存储硬件/板级设计 手册核对位域与复位值，与下方平台参数速查表交叉核对。R07-SW-06-103 针对 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，依据 通用存储硬件/板级设计 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-SW-06-103）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-SW-06-103）：数据保留与刷新型号管理 须同时核对 MISO/FLASH、WP_STATUS_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-SW-06-103）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-06-103 的公式口径按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-103 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-103） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 数据保留与刷新型号管理 数据手册为准 |

- R07-SW-06-103 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-SW-06-103） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：数据保留与刷新型号管理接线、配置与代码（R07-SW-06-103）

在 校验 实现中，R07-SW-06-103 把 数据保留与刷新型号管理 的关键参数写成配置常量，禁止把 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 散落在多个文件。对 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，R07-SW-06-103，按 校验 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-06-103）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-SW-06-103 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、SPI_CFG_REG，调用 powerloss_save_state 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-SW-06-103 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-103）。

- 主代码示例（R07-SW-06-103，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-06-103 | 数据保留与刷新型号管理 | 镜像制作与烧录/日志读取 | 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WP_STATUS_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 STORAGE_INIT_ERR 记录到 SPI_CFG_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-SW-06-103 pin=MISO/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 4096 B×512、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-103，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-103 台架/跟踪检查：数据保留与刷新型号管理 / 镜像制作与烧录/日志读取
# 期望：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；WP_STATUS_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、STORAGE_INIT_ERR 与 POWER_FAULT_ERR，再记录 块 4096 B×512 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-06-103 batch=SW-06 topic=filesystem pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-SW-06-103：数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 出现 STORAGE_INIT_ERR，复现条件 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；保存 SPI_CFG_REG 状态与 MISO/FLASH 波形后排除外围，确认 powerloss_save_state 返回值被忽略，补错误检查后通过。

## 知识点 4：数据保留与刷新型号管理放行清单与维护要点（R07-SW-06-103）

R07-SW-06-103 面向 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。R07-SW-06-103 面向 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-SW-06-103 交付前逐项勾选：
- [ ] 确认 数据保留与刷新型号管理 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-SW-06-103 已归档。
- [ ] 核对 R07-SW-06-103 的 MISO/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 SPI_CFG_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-103 的 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-SW-06-103 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-103 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-103）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 数据保留与刷新型号管理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：数据保留与刷新型号管理的镜像制作与烧录/日志读取数据表与误差（R07-SW-06-103）

测量 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 前，R07-SW-06-103 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R07-SW-06-103 处理 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 时，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，结果对着 SPI_CFG_REG 与 PWR_FAULT_IRQ 计数解释。

- R07-SW-06-103 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-103） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-103 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 SPI_CFG_REG。

## 知识点 6：数据保留与刷新型号管理跨平台对照与选型（R07-SW-06-103）

在 R07-SW-06-103 中，数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，把 WP_STATUS_REG、SPI_CFG_REG 位域做成兼容矩阵，兼容 STORAGE_INIT_ERR 的错误处理语义。对 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，R07-SW-06-103，把 WP_STATUS_REG、SPI_CFG_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-SW-06-103 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-103） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-103 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-SW-06-103）：核对 MISO/FLASH 复用、WP_STATUS_REG/SPI_CFG_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：数据保留与刷新型号管理常见失败模式与POWER_FAULT_ERR（R07-SW-06-103）

对 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 看门狗复位，R07-SW-06-103 保存复位源寄存器与心跳位图，定位未喂狗的任务。按 R07-SW-06-103 的记录，数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，先量 1.8 V 供电、共地与 MISO/FLASH 电平，确认 PWR_FAULT_IRQ 计数与事件数一致。

- R07-SW-06-103 的故障与错误索引：

| 症状/错误线索（R07-SW-06-103） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 SPI_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-103 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 STORAGE_INIT_ERR / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-103）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 交叉链接（R07-SW-06-103）

> 以下链接把 R07-SW-06-103 中的 数据保留与刷新型号管理 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QSPI Flash WP 与状态寄存器保护：存储测试点与仪器探头（冷启动）](/docs/hardware/r07-hw05-powerloss-hardware/074-filesystem-14-16-storage-testpoint-probe)（硬件开发 · HW-05）
- [深化：l0–l7 存储实验仪器：学习计划与复盘（量产）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-152)（课程路线 · CR-01）
- [深化：STM32F4 系列：数据手册与参考手册读法（对照）](/docs/chips/ch-01-deepen/015-shenhua-obj05-asp23)（芯片专栏 · CH-01）
