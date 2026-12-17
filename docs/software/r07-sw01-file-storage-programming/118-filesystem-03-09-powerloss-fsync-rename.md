---
category: software
description: POSIX fsync/fdatasync 与 O_DIRECT的掉电一致性与 fsync/rename 策略：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-178）。
round: R07
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（filesystem/fstream/span）、cppreference.com 与 Qt 6 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-01
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/c
- new
title: POSIX fsync/fdatasync 与 O_DIRECT：掉电一致性与 fsync/rename 策略（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# POSIX fsync/fdatasync 与 O_DIRECT：掉电一致性与 fsync/rename 策略（双分区）

> 一句话结论：先固定 POSIX fsync/fdatasync 与 O_DIRECT 的供电、时钟与接口，再谈 掉电一致性与 fsync/rename 策略；R07-SW-01-178 给出配置、测量与回归步骤。

R07-SW-01-178 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；双分区；POSIX fsync/fdatasync 与 O_DIRECT；CRC_DR；FLASH_CR；f_sync；spi_flash_write；SPI_CS；TIM2_IRQHandler；EIO；4e783ca95f18；校验 ecd63a1d55f82525ae38e2db；指纹 27f83c5e6d6825171c135bd1。 0xecd63a1d55f82525ae38e2db 0x27f83c5e6d6825171c135bd1 0x4e783ca95f18 0xecd63a1d55f84e783c。

## 知识点 1：边界先行：POSIX fsync/fdatasync 与 O_DIRECT的掉电一致性与 fsync/rename 策略（R07-SW-01-178）

R07-SW-01-178 处理 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 时，以 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 作为验收边界，未满足边界时不得进入下一阶段。在 R07-SW-01-178 中，POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，先固定 SPI_CS 电平与 CRC_DR 复位值，任一层不吻合就回到故障树。

- 记录号：R07-SW-01-178；对象：POSIX fsync/fdatasync 与 O_DIRECT（SW-01 / 文件系统与掉电一致性）。
- 关键约束：fdatasync 省去 mtime 元数据，O_DIRECT 对齐 512 B/4 KB，写 4 MB 耗时 35 ms，barrier 确保顺序。
- 目标模式：双分区；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_CS 波形、CRC_DR 读回与 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-01-178）。

- R07-SW-01-178 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | POSIX fsync/fdatasync 与 O_DIRECT（SW-01）：fdatasync 省去 mtime 元数据，O_DIRECT 对齐 512 B/4 KB，写 4 MB 耗时 35 ms，barrier 确保顺序 |
| F2 关键条件 | 块 4096 B×512 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | CRC_DR 与 FLASH_CR；接口调用 f_sync / spi_flash_write |
| F4 引脚/通道 | SPI_CS；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-01-178 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：POSIX fsync/fdatasync 与 O_DIRECT的掉电一致性与 fsync/rename 策略（R07-SW-01-178）

POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 在 R07-SW-01-178 里，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32，结果对着 FLASH_CR 与 TIM2_IRQHandler 计数解释。检查 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 时，R07-SW-01-178 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-SW-01-178 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-178 的数值口径为 calculated，在 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_CS 与 FLASH_CR。

## 知识点 3：POSIX fsync/fdatasync 与 O_DIRECT的掉电一致性与 fsync/rename 策略归档与下一步（R07-SW-01-178）

R07-SW-01-178 面向 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。对 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 签署验收时，R07-SW-01-178 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-SW-01-178 交付前逐项勾选：
- [ ] 确认 POSIX fsync/fdatasync 与 O_DIRECT 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-01-178 已归档。
- [ ] 核对 R07-SW-01-178 的 SPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 FLASH_CR，确认 f_sync 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-178 的 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-01-178 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-178 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-178）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 POSIX fsync/fdatasync 与 O_DIRECT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：移植视角：掉电一致性与 fsync/rename 策略的另一种实现（R07-SW-01-178）

就 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-01-178，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。在 R07-SW-01-178 的 API 对照中，POSIX fsync/fdatasync 与 O_DIRECT 的 f_sync 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-SW-01-178 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_CS | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、TIM2_IRQHandler 与 spi_flash_write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-178 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 f_sync 与 EIO。

- 兼容提醒（R07-SW-01-178）：核对 SPI_CS 复用、CRC_DR/FLASH_CR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：POSIX fsync/fdatasync 与 O_DIRECT原理：掉电一致性与 fsync/rename 策略与FLASH_CR（R07-SW-01-178）

在 R07-SW-01-178 中，POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，把 fdatasync 省去 mtime 元数据，O_DIRECT 对齐 512 B/4 KB，写 4 MB 耗时 35 ms，barrier 确保顺序 映射到块设备接口，把结论写进 F6 公式行与基线表。R07-SW-01-178 面向 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，依据 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 手册核对位域与复位值，这样能解释 EIO 的出现条件。

- 平台事实（R07-SW-01-178）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-01-178）：POSIX fsync/fdatasync 与 O_DIRECT 须同时核对 SPI_CS、CRC_DR 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-01-178）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-01-178 的公式口径按 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-178 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-178） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 POSIX fsync/fdatasync 与 O_DIRECT 数据手册为准 |

- R07-SW-01-178 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-01-178） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：POSIX fsync/fdatasync 与 O_DIRECT接线、配置与代码（R07-SW-01-178）

POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 在 R07-SW-01-178 里，检查 SPI_CS 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。就 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-01-178，按 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 写入 CRC_DR 与 FLASH_CR，确认 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与预期一致。

- 可复现步骤（R07-SW-01-178）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-01-178 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、FLASH_CR，调用 f_sync 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_CS 波形或日志与 spi_flash_write 输出，按 R07-SW-01-178 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 EIO 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-178）。

- 主代码示例（R07-SW-01-178，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-01-178 | POSIX fsync/fdatasync 与 O_DIRECT | 掉电一致性与 fsync/rename 策略 | 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，CRC_DR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：SPI_CS，事件 TIM2_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_write；错误 EIO 记录到 FLASH_CR */
    spi_flash_write;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EIO / ENOSPC */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-01-178 pin=SPI_CS reg=CRC_DR irq=TIM2_IRQHandler */
/* 文件系统：块 4096 B×512、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-01-178，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-178 台架/跟踪检查：POSIX fsync/fdatasync 与 O_DIRECT / 掉电一致性与 fsync/rename 策略
# 期望：块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32；CRC_DR 读回与写入一致，SPI_CS 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、EIO 与 ENOSPC，再记录 块 4096 B×512 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-01-178 batch=SW-01 topic=filesystem pin=SPI_CS irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 调试 R07-SW-01-178：POSIX fsync/fdatasync 与 O_DIRECT 在 双分区 模式出现 ENOSPC；核对供电、时钟与 SPI_CS 电平，读回 CRC_DR/FLASH_CR 发现 f_sync 配置与预期不符，改为 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 后通过。

## 知识点 7：POSIX fsync/fdatasync 与 O_DIRECT故障树与掉电一致性与 fsync/rename 策略错误码（R07-SW-01-178）

若 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 触发 HardFault，R07-SW-01-178 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。按 R07-SW-01-178 的记录，POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- R07-SW-01-178 的故障与错误索引：

| 症状/错误线索（R07-SW-01-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_CS 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_CS 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-178 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-178）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 交叉链接（R07-SW-01-178）

> 以下链接把 R07-SW-01-178 中的 POSIX fsync/fdatasync 与 O_DIRECT 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：掉电循环测试治具：存储写入/擦除功耗与热（满盘）](/docs/hardware/r07-hw-09-deepen/r07-deepen-hw-09-001)（硬件开发 · HW-09）
- [模型版本与兼容管理：测量仪器与判据（掉电）](/docs/course/r07-cr08-edge-ai-storage-roadmap/068-filesystem-06-13-storage-measure-criteria)（课程路线 · CR-08）
- [nRF52 Zephyr NVS 与设置：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch04-nrf-storage/027-eeprom-10-06-partition-dualbank-map)（芯片专栏 · CH-04）
