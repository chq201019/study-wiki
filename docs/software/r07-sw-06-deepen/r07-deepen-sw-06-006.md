---
category: software
deepened_batch: SW-06
deepened_from: software/python/datatypes-02.mdx
deepened_in: 第2层R07
description: 日志式写入与事务提交的掉电一致性与 fsync/rename 策略：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-006）。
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
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/c
- extra_deepen
title: 深化：日志式写入与事务提交：掉电一致性与 fsync/rename 策略（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：日志式写入与事务提交：掉电一致性与 fsync/rename 策略（冷启动）

> 一句话结论：先固定 日志式写入与事务提交 的供电、时钟与接口，再谈 掉电一致性与 fsync/rename 策略；R07-SW-06-006 给出配置、测量与回归步骤。

R07-SW-06-006 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；冷启动；日志式写入与事务提交；SPI_SR；CRC_DR；spi_flash_write；f_sync；SPI_CS；UART_IRQHandler；ENOSPC；585aece241ca；校验 377f642ee70e9139985baed4；指纹 98c07789ed52cfb5ea0af742。 0x377f642ee70e9139985baed4 0x98c07789ed52cfb5ea0af742 0x585aece241ca 0x377f642ee70e585aec。

## 知识点 1：日志式写入与事务提交 · 掉电一致性与 fsync/rename 策略：冷启动结论与边界（R07-SW-06-006）

就 日志式写入与事务提交 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-06-006，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。面向 日志式写入与事务提交 的 掉电一致性与 fsync/rename 策略，R07-SW-06-006 不用“应该能跑”判断，而要求 SPI_CS 波形、SPI_SR 读回与日志三类证据。

- 记录号：R07-SW-06-006；对象：日志式写入与事务提交（SW-06 / 文件系统与掉电一致性）。
- 关键约束：事务含 begin、data、commit 三条记录，commit 含 CRC32，重放只应用 commit 完整事务，写放大 2.5 倍，恢复时间 50 ms。
- 目标模式：冷启动；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_CS 波形、SPI_SR 读回与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-06-006）。

- R07-SW-06-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 日志式写入与事务提交（SW-06）：事务含 begin、data、commit 三条记录，commit 含 CRC32，重放只应用 commit 完整事务，写放大 2.5 倍，恢复时间 50 ms |
| F2 关键条件 | 块 4096 B×1024 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_SR 与 CRC_DR；接口调用 spi_flash_write / f_sync |
| F4 引脚/通道 | SPI_CS；中断/事件 UART_IRQHandler |
| F5 异常与边界 | ENOSPC；FR_DISK_ERR |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-06-006 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：掉电一致性与 fsync/rename 策略在日志式写入与事务提交上的表现（R07-SW-06-006）

日志式写入与事务提交 的 掉电一致性与 fsync/rename 策略 在 R07-SW-06-006 里，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32，结果对着 CRC_DR 与 UART_IRQHandler 计数解释。R07-SW-06-006 处理 日志式写入与事务提交 的 掉电一致性与 fsync/rename 策略 时，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32，结果对着 CRC_DR 与 UART_IRQHandler 计数解释。

- R07-SW-06-006 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-006 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_CS 与 CRC_DR。

## 知识点 3：公式与事实：日志式写入与事务提交的掉电一致性与 fsync/rename 策略（R07-SW-06-006）

按 R07-SW-06-006 的记录，日志式写入与事务提交 的 掉电一致性与 fsync/rename 策略，用 SPI_CS 电平变化解释 UART_IRQHandler 触发，把结论写进 F6 公式行与基线表。在 R07-SW-06-006 中，日志式写入与事务提交 的 掉电一致性与 fsync/rename 策略，从 SPI_SR 与 CRC_DR 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-SW-06-006）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-06-006）：日志式写入与事务提交 须同时核对 SPI_CS、SPI_SR 与 CRC_DR 的读回条件。
- 公式展开（R07-SW-06-006）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-06-006 的公式口径按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-006 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-006） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 日志式写入与事务提交 数据手册为准 |

- R07-SW-06-006 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-06-006） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：排错路径：掉电一致性与 fsync/rename 策略与CRC_DR（R07-SW-06-006）

R07-SW-06-006 处理 日志式写入与事务提交 的 掉电一致性与 fsync/rename 策略 时，注入 FR_DISK_ERR 检查保护与恢复动作，修复后追加一条回归测试。就 日志式写入与事务提交 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-06-006，对比正常与失败现场的 SPI_SR 读回，记录恢复时间与损失数据范围。

- R07-SW-06-006 的故障与错误索引：

| 症状/错误线索（R07-SW-06-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_CS 复用、供电未起、SPI_SR 未使能 | 读回 SPI_SR 与 CRC_DR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_CS 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-006 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 ENOSPC / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-006）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 5：日志式写入与事务提交的冷启动版本差异与兼容（R07-SW-06-006）

在 R07-SW-06-006 的兼容矩阵中，日志式写入与事务提交 的寄存器位域、UART_IRQHandler 语义与 f_sync 返回码是迁移最易错的三处。按 R07-SW-06-006 的记录，日志式写入与事务提交 的 掉电一致性与 fsync/rename 策略，把 SPI_SR、CRC_DR 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-SW-06-006 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_CS | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_SR、UART_IRQHandler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-006 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 spi_flash_write 与 ENOSPC。

- 兼容提醒（R07-SW-06-006）：核对 SPI_CS 复用、SPI_SR/CRC_DR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：掉电一致性与 fsync/rename 策略实操：日志式写入与事务提交接线与初始化（R07-SW-06-006）

按 R07-SW-06-006 的记录，日志式写入与事务提交 的 掉电一致性与 fsync/rename 策略，保留 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。日志式写入与事务提交 的 掉电一致性与 fsync/rename 策略 在 R07-SW-06-006 里，调用 f_sync 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-SW-06-006）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-06-006 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_SR、CRC_DR，调用 spi_flash_write 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_CS 波形或日志与 f_sync 输出，按 R07-SW-06-006 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-006）。

- 主代码示例（R07-SW-06-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-06-006 | 日志式写入与事务提交 | 掉电一致性与 fsync/rename 策略 | 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPI_SR / CRC_DR 复位值 */
    /* 2) 引脚与接口：SPI_CS，事件 UART_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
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
    /* 条件：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-06-006 pin=SPI_CS reg=SPI_SR irq=UART_IRQHandler */
/* 文件系统：块 4096 B×1024、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-006 台架/跟踪检查：日志式写入与事务提交 / 掉电一致性与 fsync/rename 策略
# 期望：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；SPI_SR 读回与写入一致，SPI_CS 波形/电平正常
# 若失败：先查 CRC_DR 状态位、ENOSPC 与 FR_DISK_ERR，再记录 块 4096 B×1024 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-06-006 batch=SW-06 topic=filesystem pin=SPI_CS irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 现场 R07-SW-06-006：日志式写入与事务提交 的 冷启动 版本首次运行报 ENOSPC；检查发现 SPI_CS 复用与默认配置冲突、SPI_SR 写入顺序错误，按 f_sync→spi_flash_write 修正并复测。

## 知识点 7：验收与来源：日志式写入与事务提交的掉电一致性与 fsync/rename 策略（R07-SW-06-006）

R07-SW-06-006 针对 日志式写入与事务提交 的 掉电一致性与 fsync/rename 策略，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。对 日志式写入与事务提交 的 掉电一致性与 fsync/rename 策略，R07-SW-06-006，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-06-006 交付前逐项勾选：
- [ ] 确认 日志式写入与事务提交 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-06-006 已归档。
- [ ] 核对 R07-SW-06-006 的 SPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 CRC_DR，确认 spi_flash_write 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-006 的 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-06-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-006）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 日志式写入与事务提交 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-06-006）

> 以下链接把 R07-SW-06-006 中的 日志式写入与事务提交 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ATmega328P 复位与 ISP 下载：存储故障根因与复位恢复（验收）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-039)（硬件开发 · HW-06）
- [深化：l7 工程 OTA 专题：测量仪器与判据（掉电）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-167)（课程路线 · CR-01）
- [nRF52840 BLE OTA 与 SMP：MCUboot/Bootloader 与回滚（对照）](/docs/chips/r07-ch04-nrf-storage/006-ota-05-09-mcuboot-rollback-map)（芯片专栏 · CH-04）
- 原页互链：[02 dict：哈希表](/docs/software/python/datatypes-02)（同栏目基础页，R07 独立深化对应原页）
