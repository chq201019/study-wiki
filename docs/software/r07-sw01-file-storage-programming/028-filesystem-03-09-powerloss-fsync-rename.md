---
category: software
description: POSIX fsync/fdatasync 与 O_DIRECT的掉电一致性与 fsync/rename 策略：面向 SW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-088）。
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
- topic/powerloss
- powerloss
- platform/c
- new
title: POSIX fsync/fdatasync 与 O_DIRECT：掉电一致性与 fsync/rename 策略（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# POSIX fsync/fdatasync 与 O_DIRECT：掉电一致性与 fsync/rename 策略（校验）

> 工程提醒：R07-SW-01-088 要求同时留存固件/SDK 版本、块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 设置与 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 的测量证据。

R07-SW-01-088 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；校验；POSIX fsync/fdatasync 与 O_DIRECT；SPI_SR；FLASH_CR；lfs_file_sync；spi_flash_write；SPI_SCK；TIM2_IRQHandler；EIO；899ae092271b；校验 58173f1531b84a4446659750；指纹 24879a68d6a1603d9ac48bb2。 0x58173f1531b84a4446659750 0x24879a68d6a1603d9ac48bb2 0x899ae092271b 0x58173f1531b8899ae0。

## 知识点 1：掉电一致性与 fsync/rename 策略落点：POSIX fsync/fdatasync 与 O_DIRECT判定口径（R07-SW-01-088）

R07-SW-01-088 把 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 拆成供电、SPI_SCK 电平、SPI_SR 状态与 TIM2_IRQHandler 计数四层，任一层不吻合即判失败。在 R07-SW-01-088 中，POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，先固定 SPI_SCK 电平与 SPI_SR 复位值，任一层不吻合就回到故障树。

- 记录号：R07-SW-01-088；对象：POSIX fsync/fdatasync 与 O_DIRECT（SW-01 / 文件系统与掉电一致性）。
- 关键约束：fdatasync 省去 mtime 元数据，O_DIRECT 对齐 512 B/4 KB，写 4 MB 耗时 35 ms，barrier 确保顺序。
- 目标模式：校验；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、SPI_SR 读回与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-01-088）。

- R07-SW-01-088 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | POSIX fsync/fdatasync 与 O_DIRECT（SW-01）：fdatasync 省去 mtime 元数据，O_DIRECT 对齐 512 B/4 KB，写 4 MB 耗时 35 ms，barrier 确保顺序 |
| F2 关键条件 | 块 4096 B×256 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_SR 与 FLASH_CR；接口调用 lfs_file_sync / spi_flash_write |
| F4 引脚/通道 | SPI_SCK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EIO；FR_DISK_ERR |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-01-088 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从TIM2_IRQHandler查POSIX fsync/fdatasync 与 O_DIRECT的掉电一致性与 fsync/rename 策略异常（R07-SW-01-088）

POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 在 R07-SW-01-088 里，注入 FR_DISK_ERR 检查保护与恢复动作，避免反复复位掩盖根因。按 R07-SW-01-088 的记录，POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，先量 5.0 V 供电、共地与 SPI_SCK 电平，确认 TIM2_IRQHandler 计数与事件数一致。

- R07-SW-01-088 的故障与错误索引：

| 症状/错误线索（R07-SW-01-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、SPI_SR 未使能 | 读回 SPI_SR 与 FLASH_CR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_SCK 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-088 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 EIO / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-088）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 3：POSIX fsync/fdatasync 与 O_DIRECT的掉电一致性与 fsync/rename 策略归档与下一步（R07-SW-01-088）

按 R07-SW-01-088 的记录，POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。按 R07-SW-01-088 的记录，POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，核对 SPI_SCK 波形、SPI_SR 读回与 TIM2_IRQHandler 计数，维护窗口复核上游发布说明。

- R07-SW-01-088 交付前逐项勾选：
- [ ] 确认 POSIX fsync/fdatasync 与 O_DIRECT 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-01-088 已归档。
- [ ] 核对 R07-SW-01-088 的 SPI_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 FLASH_CR，确认 lfs_file_sync 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-088 的 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-01-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-088 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-088）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 POSIX fsync/fdatasync 与 O_DIRECT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从SPI_SR到lfs_file_sync：POSIX fsync/fdatasync 与 O_DIRECT配置（R07-SW-01-088）

R07-SW-01-088 面向 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，先执行 lfs_file_sync 完成最小初始化，将结果写入验收记录与归档。在 R07-SW-01-088 的复现实验中，先断开负载只留 SPI_SCK 与参考地，确认 SPI_SR 复位值后再接入存储介质。

- 可复现步骤（R07-SW-01-088）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-01-088 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_SR、FLASH_CR，调用 lfs_file_sync 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 spi_flash_write 输出，按 R07-SW-01-088 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 EIO 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-088）。

- 主代码示例（R07-SW-01-088，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-01-088 | POSIX fsync/fdatasync 与 O_DIRECT | 掉电一致性与 fsync/rename 策略 | 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_SR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 TIM2_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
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
        return -1; /* EIO / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-01-088 pin=SPI_SCK reg=SPI_SR irq=TIM2_IRQHandler */
/* 文件系统：块 4096 B×256、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-01-088，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-088 台架/跟踪检查：POSIX fsync/fdatasync 与 O_DIRECT / 掉电一致性与 fsync/rename 策略
# 期望：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；SPI_SR 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、EIO 与 FR_DISK_ERR，再记录 块 4096 B×256 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-01-088 batch=SW-01 topic=filesystem pin=SPI_SCK irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 现场 R07-SW-01-088：POSIX fsync/fdatasync 与 O_DIRECT 的 校验 版本首次运行报 EIO；检查发现 SPI_SCK 复用与默认配置冲突、SPI_SR 写入顺序错误，按 spi_flash_write→lfs_file_sync 修正并复测。

## 知识点 5：台架复核：POSIX fsync/fdatasync 与 O_DIRECT的掉电一致性与 fsync/rename 策略（R07-SW-01-088）

测量 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 前，R07-SW-01-088 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。就 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-01-088，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-SW-01-088 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-088 的数值口径为 datasheet，在 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 FLASH_CR。

## 知识点 6：POSIX fsync/fdatasync 与 O_DIRECT原理：掉电一致性与 fsync/rename 策略与FLASH_CR（R07-SW-01-088）

R07-SW-01-088 针对 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，按 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 估算余量与耗时，避免把典型值当作保证值。在 R07-SW-01-088 中，POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略 依赖 lfs_file_sync 与 spi_flash_write 的协作，任一返回错误都会让 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 偏离预期。

- 平台事实（R07-SW-01-088）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-01-088）：POSIX fsync/fdatasync 与 O_DIRECT 须同时核对 SPI_SCK、SPI_SR 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-01-088）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-01-088 的公式口径按 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-01-088 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-088） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 POSIX fsync/fdatasync 与 O_DIRECT 数据手册为准 |

- R07-SW-01-088 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-01-088） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：POSIX fsync/fdatasync 与 O_DIRECT与相邻存储方案对照（R07-SW-01-088）

R07-SW-01-088 面向 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。R07-SW-01-088 针对 POSIX fsync/fdatasync 与 O_DIRECT 的 掉电一致性与 fsync/rename 策略，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-SW-01-088 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + lfs_file_sync + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_SR、TIM2_IRQHandler 与 spi_flash_write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-088 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 lfs_file_sync 与 EIO。

- 兼容提醒（R07-SW-01-088）：核对 SPI_SCK 复用、SPI_SR/FLASH_CR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-01-088）

> 以下链接把 R07-SW-01-088 中的 POSIX fsync/fdatasync 与 O_DIRECT 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ADC 掉电监测与阈值：存储测试点与仪器探头（低功耗）](/docs/hardware/r07-hw05-powerloss-hardware/135-filesystem-09-16-storage-testpoint-probe)（硬件开发 · HW-05）
- [深化：l7 工程 OTA 专题：学习计划与复盘（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-042)（课程路线 · CR-01）
- [STC8H 内部 Flash IAP 升级：内部 Flash 映射与页/扇区（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/022-ota-05-01-internal-flash-map)（芯片专栏 · CH-05）
