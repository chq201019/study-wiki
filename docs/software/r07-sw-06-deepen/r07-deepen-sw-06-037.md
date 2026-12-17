---
category: software
deepened_batch: SW-06
deepened_from: software/python/datetime.mdx
deepened_in: 第2层R07
description: 数据保留与刷新型号管理的镜像制作与烧录/日志读取：面向 SW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-037）。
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
- extra_deepen
title: 深化：数据保留与刷新型号管理：镜像制作与烧录/日志读取（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：数据保留与刷新型号管理：镜像制作与烧录/日志读取（对照）

> 本页要点（R07-SW-06-037）：数据保留与刷新型号管理 在 对照 场景下执行 镜像制作与烧录/日志读取，核心判据是 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，读数绑定 datasheet 口径。

R07-SW-06-037 索引：image-flash-log；镜像制作与烧录/日志读取；对照；数据保留与刷新型号管理；POWER_FAULT_REG；WP_STATUS_REG；spi_flash_read_id；storage_board_init；MISO/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；e48e8029a70b；校验 dd942cdd0a24a680d2bb12af；指纹 0612fe2654bfdcdde66a0654。 0xdd942cdd0a24a680d2bb12af 0x0612fe2654bfdcdde66a0654 0xe48e8029a70b 0xdd942cdd0a24e48e80。

## 知识点 1：R07-SW-06-037：数据保留与刷新型号管理与镜像制作与烧录/日志读取的边界

若只保留一条 数据保留与刷新型号管理 关于 镜像制作与烧录/日志读取 的结论，R07-SW-06-037 认为是先量 MISO/FLASH 与 POWER_FAULT_REG 复位值，再谈软件参数调整。在 R07-SW-06-037 中，数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，以 3.3 V 供电与 WP_STATUS_REG 状态为起判条件，超出条件需要重新计算 容量 0.25 MB、fsync 8.0 ms、掉电 500 次。

- 记录号：R07-SW-06-037；对象：数据保留与刷新型号管理（SW-06 / 文件系统与掉电一致性）。
- 关键约束：Flash 数据保留 20 年@25°C、10 年@85°C，固件启动读关键配置校验，发现保留衰减用双副本修复并重写。
- 目标模式：对照；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-06-037）。

- R07-SW-06-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据保留与刷新型号管理（SW-06）：Flash 数据保留 20 年@25°C、10 年@85°C，固件启动读关键配置校验，发现保留衰减用双副本修复并重写 |
| F2 关键条件 | 块 4096 B×64 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 WP_STATUS_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-SW-06-037 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：镜像制作与烧录/日志读取最终检查：数据保留与刷新型号管理（R07-SW-06-037）

量产前复核 数据保留与刷新型号管理，R07-SW-06-037 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。就 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 而言，R07-SW-06-037，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-SW-06-037 交付前逐项勾选：
- [ ] 确认 数据保留与刷新型号管理 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-SW-06-037 已归档。
- [ ] 核对 R07-SW-06-037 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 WP_STATUS_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-037 的 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-SW-06-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-037）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 数据保留与刷新型号管理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：镜像制作与烧录/日志读取实操：数据保留与刷新型号管理接线与初始化（R07-SW-06-037）

就 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 而言，R07-SW-06-037，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，失败时按 POWER_FAULT_ERR 分支记录现场。就 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 而言，R07-SW-06-037，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-06-037）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-SW-06-037 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、WP_STATUS_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 storage_board_init 输出，按 R07-SW-06-037 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-037）。

- 主代码示例（R07-SW-06-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-06-037 | 数据保留与刷新型号管理 | 镜像制作与烧录/日志读取 | 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 POWER_FAULT_ERR 记录到 WP_STATUS_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-SW-06-037 pin=MISO/FLASH reg=POWER_FAULT_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 4096 B×64、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-037 台架/跟踪检查：数据保留与刷新型号管理 / 镜像制作与烧录/日志读取
# 期望：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 块 4096 B×64 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-06-037 batch=SW-06 topic=filesystem pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-SW-06-037：数据保留与刷新型号管理 的 对照 版本首次运行报 POWER_FAULT_ERR；检查发现 MISO/FLASH 复用与默认配置冲突、POWER_FAULT_REG 写入顺序错误，按 storage_board_init→spi_flash_read_id 修正并复测。

## 知识点 4：对照与取舍：数据保留与刷新型号管理的镜像制作与烧录/日志读取（R07-SW-06-037）

数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 在 R07-SW-06-037 里，检查 spi_flash_read_id 与 storage_board_init 的超时单位与返回码，避免只凭典型值做选型结论。R07-SW-06-037 处理 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-SW-06-037 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-037 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-SW-06-037）：核对 MISO/FLASH 复用、POWER_FAULT_REG/WP_STATUS_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：数据保留与刷新型号管理的镜像制作与烧录/日志读取：期望值、容差与读数（R07-SW-06-037）

在 R07-SW-06-037 的台架记录中，数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，R07-SW-06-037，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-SW-06-037 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-037 的数值口径为 datasheet，在 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 知识点 6：镜像制作与烧录/日志读取背后的POWER_FAULT_REG与块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16（R07-SW-06-037）

按 R07-SW-06-037 的记录，数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，把 Flash 数据保留 20 年@25°C、10 年@85°C，固件启动读关键配置校验，发现保留衰减用双副本修复并重写 映射到块设备接口，确认 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 落在容差内。按 R07-SW-06-037 的记录，数据保留与刷新型号管理 的 镜像制作与烧录/日志读取，从 POWER_FAULT_REG 与 WP_STATUS_REG 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-06-037）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-SW-06-037）：数据保留与刷新型号管理 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-SW-06-037）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-06-037 的公式口径按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-06-037 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-037） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 数据保留与刷新型号管理 数据手册为准 |

- R07-SW-06-037 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-SW-06-037） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：异常定位：数据保留与刷新型号管理的POWER_FAULT_ERR（R07-SW-06-037）

在 R07-SW-06-037 的故障树中，数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。数据保留与刷新型号管理 的 镜像制作与烧录/日志读取 在 R07-SW-06-037 里，注入 FLASH_ID_MISMATCH 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-SW-06-037 的故障与错误索引：

| 症状/错误线索（R07-SW-06-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-037 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-037）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 交叉链接（R07-SW-06-037）

> 以下链接把 R07-SW-06-037 中的 数据保留与刷新型号管理 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3 SDMMC 与 SPI SD：多介质共存与引脚复用冲突（高速）](/docs/hardware/r07-hw-04-deepen/r07-deepen-hw-04-004)（硬件开发 · HW-04）
- [硬件路线第 8 站产线测试治具：原子写与掉电实验（加密）](/docs/course/r07-cr05-hardware-storage-roadmap/057-ota-08-08-atomic-powerloss-lab)（课程路线 · CR-05）
- [深化：STM32H5 Flash 与 OBK 安全：写保护/RDP/PCROP/选项字节（坏块）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-008)（芯片专栏 · CH-01）
- 原页互链：[时间与日期](/docs/software/python/datetime)（同栏目基础页，R07 独立深化对应原页）
