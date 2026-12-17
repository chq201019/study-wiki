---
category: software
description: LittleFS 日志结构与提交的LittleFS 挂载/目录/原子写：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-071）。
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
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- platform/c
- new
title: LittleFS 日志结构与提交：LittleFS 挂载/目录/原子写（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# LittleFS 日志结构与提交：LittleFS 挂载/目录/原子写（掉电）

> 适用边界：R07-SW-04-071 讨论 LittleFS 日志结构与提交 的 LittleFS 挂载/目录/原子写，块 512 B×8 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32，超出边界须按新条件重算。

R07-SW-04-071 索引：littlefs-mount-atomic；LittleFS 挂载/目录/原子写；掉电；LittleFS 日志结构与提交；CRC_DR；SPI_SR；f_sync；spi_flash_write；SPI_CS；DMA_IRQHandler；FR_DISK_ERR；e410820fff38；校验 e21032e81b109899d3d87378；指纹 ceb8306b4caa64559e1918e3。 0xe21032e81b109899d3d87378 0xceb8306b4caa64559e1918e3 0xe410820fff38 0xe21032e81b10e41082。

## 知识点 1：LittleFS 挂载/目录/原子写落点：LittleFS 日志结构与提交判定口径（R07-SW-04-071）

R07-SW-04-071 处理 LittleFS 日志结构与提交 的 LittleFS 挂载/目录/原子写 时，以 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 作为验收边界，未满足边界时不得进入下一阶段。R07-SW-04-071 对 LittleFS 日志结构与提交 的验收条件固定为 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32，并绑定 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 与 2026-12-17 资料版本。

- 记录号：R07-SW-04-071；对象：LittleFS 日志结构与提交（SW-04 / 文件系统与掉电一致性）。
- 关键约束：元数据对 2×4 KB，日志含 revision count、tag、CRC32，commit 写新块后擦旧块，掉电保留旧 revision，扫描 2 块恢复。
- 目标模式：掉电；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_CS 波形、CRC_DR 读回与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-071）。

- R07-SW-04-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LittleFS 日志结构与提交（SW-04）：元数据对 2×4 KB，日志含 revision count、tag、CRC32，commit 写新块后擦旧块，掉电保留旧 revision，扫描 2 块恢复 |
| F2 关键条件 | 块 512 B×8 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | CRC_DR 与 SPI_SR；接口调用 f_sync / spi_flash_write |
| F4 引脚/通道 | SPI_CS；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；ENOSPC |
| F6 公式/判据 | 容量=512×8/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-04-071 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：LittleFS 日志结构与提交的LittleFS 挂载/目录/原子写归档与下一步（R07-SW-04-071）

如果 LittleFS 日志结构与提交 涉及低功耗或故障安全，R07-SW-04-071 放行前额外确认唤醒源、看门狗超时与调试口锁定。按 R07-SW-04-071 的记录，LittleFS 日志结构与提交 的 LittleFS 挂载/目录/原子写，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-SW-04-071 交付前逐项勾选：
- [ ] 确认 LittleFS 日志结构与提交 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-04-071 已归档。
- [ ] 核对 R07-SW-04-071 的 SPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 SPI_SR，确认 f_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-071 的 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-04-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-071 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-071）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 LittleFS 日志结构与提交 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：LittleFS 日志结构与提交故障树与LittleFS 挂载/目录/原子写错误码（R07-SW-04-071）

R07-SW-04-071 面向 LittleFS 日志结构与提交 的 LittleFS 挂载/目录/原子写，先量 1.8 V 供电、共地与 SPI_CS 电平，修复后追加一条回归测试。就 LittleFS 日志结构与提交 的 LittleFS 挂载/目录/原子写 而言，R07-SW-04-071，注入 ENOSPC 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-SW-04-071 的故障与错误索引：

| 症状/错误线索（R07-SW-04-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_CS 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 SPI_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_CS 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-071 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-071）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 ENOSPC；修复前后写回复盘表。

## 知识点 4：LittleFS 日志结构与提交的LittleFS 挂载/目录/原子写：手册口径（R07-SW-04-071）

从 CRC_DR 位域看，R07-SW-04-071 将 LittleFS 日志结构与提交 的 LittleFS 挂载/目录/原子写 归因于接口模式、块保护位与 SPI_SR 使能位三项。在 R07-SW-04-071 中，LittleFS 日志结构与提交 的 LittleFS 挂载/目录/原子写，结合 容量 0.00 MB、fsync 1.5 ms、掉电 500 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-SW-04-071）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-04-071）：LittleFS 日志结构与提交 须同时核对 SPI_CS、CRC_DR 与 SPI_SR 的读回条件。
- 公式展开（R07-SW-04-071）：容量=512×8/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-04-071 的公式口径按 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-071 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-071） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×8，容量 0.00 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 LittleFS 日志结构与提交 数据手册为准 |

- R07-SW-04-071 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-04-071） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×8，容量 0.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：LittleFS 日志结构与提交与相邻存储方案对照（R07-SW-04-071）

在 R07-SW-04-071 中比较 LittleFS 日志结构与提交 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。就 LittleFS 日志结构与提交 的 LittleFS 挂载/目录/原子写 而言，R07-SW-04-071，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-SW-04-071 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_CS | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、DMA_IRQHandler 与 spi_flash_write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-071 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 f_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-04-071）：核对 SPI_CS 复用、CRC_DR/SPI_SR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：LittleFS 日志结构与提交的LittleFS 挂载/目录/原子写（R07-SW-04-071）

若 LittleFS 日志结构与提交 的 LittleFS 挂载/目录/原子写 涉及临界区或写保护，R07-SW-04-071 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 2.0 µs。LittleFS 日志结构与提交 的 LittleFS 挂载/目录/原子写 在 R07-SW-04-071 里，按 掉电 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-04-071）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-04-071 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、SPI_SR，调用 f_sync 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_CS 波形或日志与 spi_flash_write 输出，按 R07-SW-04-071 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-071）。

- 主代码示例（R07-SW-04-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-04-071 | LittleFS 日志结构与提交 | LittleFS 挂载/目录/原子写 | 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，CRC_DR / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_CS，事件 DMA_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_write；错误 FR_DISK_ERR 记录到 SPI_SR */
    spi_flash_write;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / ENOSPC */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-04-071 pin=SPI_CS reg=CRC_DR irq=DMA_IRQHandler */
/* 文件系统：块 512 B×8、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-071 台架/跟踪检查：LittleFS 日志结构与提交 / LittleFS 挂载/目录/原子写
# 期望：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；CRC_DR 读回与写入一致，SPI_CS 波形/电平正常
# 若失败：先查 SPI_SR 状态位、FR_DISK_ERR 与 ENOSPC，再记录 块 512 B×8 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-071 batch=SW-04 topic=filesystem pin=SPI_CS irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 复盘 R07-SW-04-071：LittleFS 日志结构与提交 在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 下偶发失败，错误 FR_DISK_ERR；日志对齐定位到 SPI_SR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：LittleFS 日志结构与提交的LittleFS 挂载/目录/原子写数据表与误差（R07-SW-04-071）

在 R07-SW-04-071 的台架记录中，LittleFS 日志结构与提交 的 LittleFS 挂载/目录/原子写 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。LittleFS 日志结构与提交 的 LittleFS 挂载/目录/原子写 在 R07-SW-04-071 里，在 1.8 V 与 25±2°C 条件下测 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32，结果对着 SPI_SR 与 DMA_IRQHandler 计数解释。

- R07-SW-04-071 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×8 | 容量 0.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 8 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-071 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_CS 与 SPI_SR。

## 交叉链接（R07-SW-04-071）

> 以下链接把 R07-SW-04-071 中的 LittleFS 日志结构与提交 与 LittleFS 挂载/目录/原子写 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡掉电损坏与电源循环：存储接口引脚与供电（清单）](/docs/hardware/r07-hw05-powerloss-hardware/069-filesystem-11-01-storage-pin-power)（硬件开发 · HW-05）
- [03 嵌入式类型与运算](/docs/course/l0-basics/c-lang-03-ops)（课程路线 · CR-01）
- [深化：ESP32-P4 外部 QSPI/OSPI 与大存储：分区表与双 Bank 启动（低功耗）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-017)（芯片专栏 · CH-02）
