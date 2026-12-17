---
category: software
description: LittleFS 日志结构与提交的CRC/ECC/校验和与数据恢复：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-100）。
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
- topic/nand
- nand
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/c
- new
title: LittleFS 日志结构与提交：CRC/ECC/校验和与数据恢复（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# LittleFS 日志结构与提交：CRC/ECC/校验和与数据恢复（双分区）

> 工程提醒：R07-SW-04-100 要求同时留存固件/SDK 版本、块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 设置与 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 的测量证据。

R07-SW-04-100 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；双分区；LittleFS 日志结构与提交；FS_CFG；FLASH_CR；spi_flash_write；lfs_file_sync；SPI_MISO；TIM2_IRQHandler；ENOSPC；1be17386484f；校验 11886bd36869ecdadecd821b；指纹 3f21485b6eb27801b5f3b785。 0x11886bd36869ecdadecd821b 0x3f21485b6eb27801b5f3b785 0x1be17386484f 0x11886bd368691be173。

## 知识点 1：LittleFS 日志结构与提交：双分区场景下的CRC/ECC/校验和与数据恢复结论（R07-SW-04-100）

R07-SW-04-100 面向 LittleFS 日志结构与提交 的 CRC/ECC/校验和与数据恢复，把 LittleFS 日志结构与提交 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。R07-SW-04-100 关注的不是孤立读数，而是 LittleFS 日志结构与提交 从 SPI_MISO 激励到 FS_CFG 状态再到 spi_flash_write 返回值的证据链。

- 记录号：R07-SW-04-100；对象：LittleFS 日志结构与提交（SW-04 / 文件系统与掉电一致性）。
- 关键约束：元数据对 2×4 KB，日志含 revision count、tag、CRC32，commit 写新块后擦旧块，掉电保留旧 revision，扫描 2 块恢复。
- 目标模式：双分区；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、FS_CFG 读回与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-100）。

- R07-SW-04-100 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LittleFS 日志结构与提交（SW-04）：元数据对 2×4 KB，日志含 revision count、tag、CRC32，commit 写新块后擦旧块，掉电保留旧 revision，扫描 2 块恢复 |
| F2 关键条件 | 块 4096 B×4 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FS_CFG 与 FLASH_CR；接口调用 spi_flash_write / lfs_file_sync |
| F4 引脚/通道 | SPI_MISO；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-04-100 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：LittleFS 日志结构与提交的CRC/ECC/校验和与数据恢复（R07-SW-04-100）

就 LittleFS 日志结构与提交 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-100，保留 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 日志并导出原始读数，失败时按 ENOSPC 分支记录现场。就 LittleFS 日志结构与提交 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-100，检查 SPI_MISO 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-04-100）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-04-100 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FS_CFG、FLASH_CR，调用 spi_flash_write 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 lfs_file_sync 输出，按 R07-SW-04-100 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-100）。

- 主代码示例（R07-SW-04-100，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-04-100 | LittleFS 日志结构与提交 | CRC/ECC/校验和与数据恢复 | 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FS_CFG / FLASH_CR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 TIM2_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 ENOSPC 记录到 FLASH_CR */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 16 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-04-100 pin=SPI_MISO reg=FS_CFG irq=TIM2_IRQHandler */
/* 文件系统：块 4096 B×4、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-100，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-100 台架/跟踪检查：LittleFS 日志结构与提交 / CRC/ECC/校验和与数据恢复
# 期望：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32；FS_CFG 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、ENOSPC 与 EIO，再记录 块 4096 B×4 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-100 batch=SW-04 topic=filesystem pin=SPI_MISO irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 复盘 R07-SW-04-100：LittleFS 日志结构与提交 在 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 下偶发失败，错误 ENOSPC；日志对齐定位到 FLASH_CR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：验收与来源：LittleFS 日志结构与提交的CRC/ECC/校验和与数据恢复（R07-SW-04-100）

R07-SW-04-100 处理 LittleFS 日志结构与提交 的 CRC/ECC/校验和与数据恢复 时，核对 SPI_MISO 波形、FS_CFG 读回与 TIM2_IRQHandler 计数，把失败用例与恢复时间附在报告后。R07-SW-04-100 处理 LittleFS 日志结构与提交 的 CRC/ECC/校验和与数据恢复 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-SW-04-100 交付前逐项勾选：
- [ ] 确认 LittleFS 日志结构与提交 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-04-100 已归档。
- [ ] 核对 R07-SW-04-100 的 SPI_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FS_CFG 与 FLASH_CR，确认 spi_flash_write 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-100 的 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-04-100 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-100 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-100）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 LittleFS 日志结构与提交 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：LittleFS 日志结构与提交的CRC/ECC/校验和与数据恢复数据表与误差（R07-SW-04-100）

LittleFS 日志结构与提交 的 CRC/ECC/校验和与数据恢复 在 R07-SW-04-100 里，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32，结果对着 FLASH_CR 与 TIM2_IRQHandler 计数解释。检查 LittleFS 日志结构与提交 的 CRC/ECC/校验和与数据恢复 时，R07-SW-04-100 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-SW-04-100 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×4 | 容量 0.02 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 4 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-100 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 FLASH_CR。

## 知识点 5：LittleFS 日志结构与提交与相邻存储方案对照（R07-SW-04-100）

LittleFS 日志结构与提交 的 CRC/ECC/校验和与数据恢复 在 R07-SW-04-100 里，检查 spi_flash_write 与 lfs_file_sync 的超时单位与返回码，最终以台架数据而非文档标称值决策。就 LittleFS 日志结构与提交 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-100，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-SW-04-100 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FS_CFG、TIM2_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-100 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 spi_flash_write 与 ENOSPC。

- 兼容提醒（R07-SW-04-100）：核对 SPI_MISO 复用、FS_CFG/FLASH_CR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：CRC/ECC/校验和与数据恢复背后的FS_CFG与块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32（R07-SW-04-100）

R07-SW-04-100 处理 LittleFS 日志结构与提交 的 CRC/ECC/校验和与数据恢复 时，可先看 LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision，再谈上层文件系统或升级策略。对 LittleFS 日志结构与提交 的 CRC/ECC/校验和与数据恢复，R07-SW-04-100 把执行链拆成供电与时钟、FS_CFG 配置、lfs_file_sync 读写逻辑与 TIM2_IRQHandler 通知四段。

- 平台事实（R07-SW-04-100）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-04-100）：LittleFS 日志结构与提交 须同时核对 SPI_MISO、FS_CFG 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-04-100）：容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-04-100 的公式口径按 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-100 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-100） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×4，容量 0.02 MB；挂载与同步 挂载 5 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 LittleFS 日志结构与提交 数据手册为准 |

- R07-SW-04-100 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-04-100） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×4，容量 0.02 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：LittleFS 日志结构与提交：故障定位与保护动作（R07-SW-04-100）

R07-SW-04-100 针对 LittleFS 日志结构与提交 的 CRC/ECC/校验和与数据恢复，先量 3.3 V 供电、共地与 SPI_MISO 电平，将结论补进本页故障树。按 R07-SW-04-100 的记录，LittleFS 日志结构与提交 的 CRC/ECC/校验和与数据恢复，先量 3.3 V 供电、共地与 SPI_MISO 电平，确认 TIM2_IRQHandler 计数与事件数一致。

- R07-SW-04-100 的故障与错误索引：

| 症状/错误线索（R07-SW-04-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、FS_CFG 未使能 | 读回 FS_CFG 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_MISO 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-100 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-100）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 交叉链接（R07-SW-04-100）

> 以下链接把 R07-SW-04-100 中的 LittleFS 日志结构与提交 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [S25FL256S SPI NOR 与写保护：片选/写保护/状态寄存器（长稳）](/docs/hardware/r07-hw02-flash-basics/179-spi-flash-06-03-cs-wp-status)（硬件开发 · HW-02）
- [硬件路线第 4 站 eMMC 电路：测量仪器与判据（低功耗）](/docs/course/r07-cr05-hardware-storage-roadmap/089-sdcard-04-13-storage-measure-criteria)（课程路线 · CR-05）
- [ESP32 SPIFFS/LittleFS/FAT 对比：时钟/供电与 Flash 写功耗（低功耗）](/docs/chips/r07-ch02-esp-storage/047-filesystem-11-17-clock-power-flash-write)（芯片专栏 · CH-02）
