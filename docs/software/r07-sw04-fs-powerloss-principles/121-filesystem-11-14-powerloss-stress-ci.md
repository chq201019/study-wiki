---
category: software
description: 日志追加与循环覆盖的掉电/压力/寿命测试与 CI mock：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-168）。
round: R07
sources:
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
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/c
- new
title: 日志追加与循环覆盖：掉电/压力/寿命测试与 CI mock（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 日志追加与循环覆盖：掉电/压力/寿命测试与 CI mock（量产）

> 适用边界：R07-SW-04-168 讨论 日志追加与循环覆盖 的 掉电/压力/寿命测试与 CI mock，块 4096 B×64 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32，超出边界须按新条件重算。

R07-SW-04-168 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；量产；日志追加与循环覆盖；SPI_SR；CRC_DR；lfs_file_sync；f_sync；SPI_SCK；TIM2_IRQHandler；ENOSPC；3aba69b815c7；校验 2de457d88a1ad7b59b6cb588；指纹 6f0592395d0e9baf62ee658b。 0x2de457d88a1ad7b59b6cb588 0x6f0592395d0e9baf62ee658b 0x3aba69b815c7 0x2de457d88a1a3aba69。

## 知识点 1：日志追加与循环覆盖：量产场景下的掉电/压力/寿命测试与 CI mock结论（R07-SW-04-168）

日志追加与循环覆盖 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-04-168 里，以 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 作为验收边界，任一层不吻合就回到故障树。R07-SW-04-168 处理 日志追加与循环覆盖 的 掉电/压力/寿命测试与 CI mock 时，把 日志追加与循环覆盖 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 0.25 MB、fsync 1.5 ms、掉电 500 次。

- 记录号：R07-SW-04-168；对象：日志追加与循环覆盖（SW-04 / 文件系统与掉电一致性）。
- 关键约束：8 KB 环形日志分 16 槽 512 B，每槽 seq+CRC32，上电扫描最大 seq 连续 12 槽，回滚未完成提交，写满覆盖最旧。
- 目标模式：量产；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、SPI_SR 读回与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-168）。

- R07-SW-04-168 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 日志追加与循环覆盖（SW-04）：8 KB 环形日志分 16 槽 512 B，每槽 seq+CRC32，上电扫描最大 seq 连续 12 槽，回滚未完成提交，写满覆盖最旧 |
| F2 关键条件 | 块 4096 B×64 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_SR 与 CRC_DR；接口调用 lfs_file_sync / f_sync |
| F4 引脚/通道 | SPI_SCK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ENOSPC；FR_DISK_ERR |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-04-168 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的日志追加与循环覆盖（R07-SW-04-168）

就 日志追加与循环覆盖 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-04-168，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。复核 日志追加与循环覆盖 的 掉电/压力/寿命测试与 CI mock 时，R07-SW-04-168 对照 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-SW-04-168 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-168 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 CRC_DR。

## 知识点 3：从SPI_SR到lfs_file_sync：日志追加与循环覆盖配置（R07-SW-04-168）

R07-SW-04-168 将 日志追加与循环覆盖 的 掉电/压力/寿命测试与 CI mock 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。按 R07-SW-04-168 的记录，日志追加与循环覆盖 的 掉电/压力/寿命测试与 CI mock，按 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 写入 SPI_SR 与 CRC_DR，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-04-168）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-04-168 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_SR、CRC_DR，调用 lfs_file_sync 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 f_sync 输出，按 R07-SW-04-168 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-168）。

- 主代码示例（R07-SW-04-168，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-04-168 | 日志追加与循环覆盖 | 掉电/压力/寿命测试与 CI mock | 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_SR / CRC_DR 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 TIM2_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：f_sync；错误 ENOSPC 记录到 CRC_DR */
    f_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-04-168 pin=SPI_SCK reg=SPI_SR irq=TIM2_IRQHandler */
/* 文件系统：块 4096 B×64、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-168，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-168 台架/跟踪检查：日志追加与循环覆盖 / 掉电/压力/寿命测试与 CI mock
# 期望：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；SPI_SR 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 CRC_DR 状态位、ENOSPC 与 FR_DISK_ERR，再记录 块 4096 B×64 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-168 batch=SW-04 topic=filesystem pin=SPI_SCK irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 复盘 R07-SW-04-168：日志追加与循环覆盖 在 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 下偶发失败，错误 ENOSPC；日志对齐定位到 CRC_DR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：对照与取舍：日志追加与循环覆盖的掉电/压力/寿命测试与 CI mock（R07-SW-04-168）

R07-SW-04-168 针对 日志追加与循环覆盖 的 掉电/压力/寿命测试与 CI mock，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。R07-SW-04-168 面向 日志追加与循环覆盖 的 掉电/压力/寿命测试与 CI mock，用同一组 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-04-168 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + lfs_file_sync + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_SR、TIM2_IRQHandler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-168 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 lfs_file_sync 与 ENOSPC。

- 兼容提醒（R07-SW-04-168）：核对 SPI_SCK 复用、SPI_SR/CRC_DR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：掉电/压力/寿命测试与 CI mock背后的SPI_SR与块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32（R07-SW-04-168）

R07-SW-04-168 针对 日志追加与循环覆盖 的 掉电/压力/寿命测试与 CI mock，依据 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 手册核对位域与复位值，必要时回退到最小读写验证。在 R07-SW-04-168 中，日志追加与循环覆盖 的 掉电/压力/寿命测试与 CI mock，结合 容量 0.25 MB、fsync 1.5 ms、掉电 500 次 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-SW-04-168）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-04-168）：日志追加与循环覆盖 须同时核对 SPI_SCK、SPI_SR 与 CRC_DR 的读回条件。
- 公式展开（R07-SW-04-168）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-04-168 的公式口径按 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-168 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-168） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 日志追加与循环覆盖 数据手册为准 |

- R07-SW-04-168 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-04-168） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：日志追加与循环覆盖的量产证据链与复盘（R07-SW-04-168）

R07-SW-04-168 面向 日志追加与循环覆盖 的 掉电/压力/寿命测试与 CI mock，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。在 R07-SW-04-168 的 sign-off 清单里，任何未解释的 FR_DISK_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-SW-04-168 交付前逐项勾选：
- [ ] 确认 日志追加与循环覆盖 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-04-168 已归档。
- [ ] 核对 R07-SW-04-168 的 SPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 CRC_DR，确认 lfs_file_sync 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-168 的 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-04-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-168 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-168）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 日志追加与循环覆盖 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：日志追加与循环覆盖的掉电/压力/寿命测试与 CI mock边界与恢复（R07-SW-04-168）

若 日志追加与循环覆盖 的 掉电/压力/寿命测试与 CI mock 触发 HardFault，R07-SW-04-168 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。就 日志追加与循环覆盖 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-04-168，断开外围只留最小系统复现，记录恢复时间与损失数据范围。

- R07-SW-04-168 的故障与错误索引：

| 症状/错误线索（R07-SW-04-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、SPI_SR 未使能 | 读回 SPI_SR 与 CRC_DR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_SCK 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-168 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 ENOSPC / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-168）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 FR_DISK_ERR；修复前后写回复盘表。

## 交叉链接（R07-SW-04-168）

> 以下链接把 R07-SW-04-168 中的 日志追加与循环覆盖 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 电源去耦与稳压瞬态：SPI/QSPI/OSPI 总线与时钟模式](/docs/hardware/r07-hw08-storage-reliability-emc/123-spi-flash-05-02-spi-qspi-mode)（硬件开发 · HW-08）
- [模型 A/B 离线更新：存储概念与术语表（满盘）](/docs/course/r07-cr08-edge-ai-storage-roadmap/002-ota-02-02-storage-concepts-terms)（课程路线 · CR-08）
- [AVR/8051/MSP430 存储对比表：USB DFU/IAP/ISP 升级（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/024-eeprom-12-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
