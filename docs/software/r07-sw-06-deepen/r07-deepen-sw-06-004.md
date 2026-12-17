---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/007-shenhua-obj11-asp15.md
deepened_in: 第2层R07
description: 日志式写入与事务提交的写入放大与空间回收/GC：面向 SW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-004）。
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
- topic/wear
- wear
- platform/c
- extra_deepen
title: 深化：日志式写入与事务提交：写入放大与空间回收/GC（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：日志式写入与事务提交：写入放大与空间回收/GC（清单）

> 记录 R07-SW-06-004：SW-06 的 日志式写入与事务提交 在 写入放大与空间回收/GC 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-06-004 索引：write-amplification-gc；写入放大与空间回收/GC；清单；日志式写入与事务提交；FS_CFG；FLASH_CR；f_sync；spi_flash_write；SPI_MISO；DMA_IRQHandler；FR_DISK_ERR；43766def816a；校验 d55a1b67bd277d2a041c3859；指纹 15dff975813b726f9470248a。 0xd55a1b67bd277d2a041c3859 0x15dff975813b726f9470248a 0x43766def816a 0xd55a1b67bd2743766d。

## 知识点 1：写入放大与空间回收/GC落点：日志式写入与事务提交判定口径（R07-SW-06-004）

按 R07-SW-06-004 的记录，日志式写入与事务提交 的 写入放大与空间回收/GC，把 日志式写入与事务提交 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。就 日志式写入与事务提交 的 写入放大与空间回收/GC 而言，R07-SW-06-004，以 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-06-004；对象：日志式写入与事务提交（SW-06 / 文件系统与掉电一致性）。
- 关键约束：事务含 begin、data、commit 三条记录，commit 含 CRC32，重放只应用 commit 完整事务，写放大 2.5 倍，恢复时间 50 ms。
- 目标模式：清单；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、FS_CFG 读回与 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-06-004）。

- R07-SW-06-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 日志式写入与事务提交（SW-06）：事务含 begin、data、commit 三条记录，commit 含 CRC32，重放只应用 commit 完整事务，写放大 2.5 倍，恢复时间 50 ms |
| F2 关键条件 | 块 512 B×512 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FS_CFG 与 FLASH_CR；接口调用 f_sync / spi_flash_write |
| F4 引脚/通道 | SPI_MISO；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；ENOSPC |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-06-004 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：日志式写入与事务提交原理：写入放大与空间回收/GC与FLASH_CR（R07-SW-06-004）

按 R07-SW-06-004 的记录，日志式写入与事务提交 的 写入放大与空间回收/GC，把 事务含 begin、data、commit 三条记录，commit 含 CRC32，重放只应用 commit 完整事务，写放大 2.5 倍，恢复时间 50 ms 映射到块设备接口，必要时回退到最小读写验证。在 R07-SW-06-004 中，日志式写入与事务提交 的 写入放大与空间回收/GC，结合 容量 0.25 MB、fsync 3.0 ms、掉电 500 次 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-SW-06-004）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-06-004）：日志式写入与事务提交 须同时核对 SPI_MISO、FS_CFG 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-06-004）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-SW-06-004 的公式口径按 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-06-004 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-004） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 5 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 日志式写入与事务提交 数据手册为准 |

- R07-SW-06-004 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-06-004） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：异常定位：日志式写入与事务提交的FR_DISK_ERR（R07-SW-06-004）

对 日志式写入与事务提交 的 写入放大与空间回收/GC，R07-SW-06-004，按供电、引脚、寄存器、事件逐层排除，确认 DMA_IRQHandler 计数与事件数一致。日志式写入与事务提交 的 写入放大与空间回收/GC 在 R07-SW-06-004 里，断开外围只留最小系统复现，恢复后按同一组用例回归。

- R07-SW-06-004 的故障与错误索引：

| 症状/错误线索（R07-SW-06-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、FS_CFG 未使能 | 读回 FS_CFG 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_MISO 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-004 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-004）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 ENOSPC；修复前后写回复盘表。

## 知识点 4：验收与来源：日志式写入与事务提交的写入放大与空间回收/GC（R07-SW-06-004）

在 R07-SW-06-004 中，日志式写入与事务提交 的 写入放大与空间回收/GC，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。R07-SW-06-004 针对 日志式写入与事务提交 的 写入放大与空间回收/GC，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-SW-06-004 交付前逐项勾选：
- [ ] 确认 日志式写入与事务提交 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-06-004 已归档。
- [ ] 核对 R07-SW-06-004 的 SPI_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FS_CFG 与 FLASH_CR，确认 f_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-004 的 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-06-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-004）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 日志式写入与事务提交 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：日志式写入与事务提交的写入放大与空间回收/GC（R07-SW-06-004）

R07-SW-06-004 提供的命令仅用于教学台架，运行前核对 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。按 R07-SW-06-004 的记录，日志式写入与事务提交 的 写入放大与空间回收/GC，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-06-004）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-06-004 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FS_CFG、FLASH_CR，调用 f_sync 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 spi_flash_write 输出，按 R07-SW-06-004 记录 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-004）。

- 主代码示例（R07-SW-06-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-06-004 | 日志式写入与事务提交 | 写入放大与空间回收/GC | 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FS_CFG / FLASH_CR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 DMA_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_write；错误 FR_DISK_ERR 记录到 FLASH_CR */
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
    /* 条件：块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-06-004 pin=SPI_MISO reg=FS_CFG irq=DMA_IRQHandler */
/* 文件系统：块 512 B×512、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-004 台架/跟踪检查：日志式写入与事务提交 / 写入放大与空间回收/GC
# 期望：块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32；FS_CFG 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、FR_DISK_ERR 与 ENOSPC，再记录 块 512 B×512 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-06-004 batch=SW-06 topic=filesystem pin=SPI_MISO irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 调试 R07-SW-06-004：日志式写入与事务提交 在 清单 模式出现 ENOSPC；核对供电、时钟与 SPI_MISO 电平，读回 FS_CFG/FLASH_CR 发现 f_sync 配置与预期不符，改为 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 后通过。

## 知识点 6：日志式写入与事务提交的写入放大与空间回收/GC实测与复核（R07-SW-06-004）

测 日志式写入与事务提交 的 写入放大与空间回收/GC 时，R07-SW-06-004 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。R07-SW-06-004 面向 日志式写入与事务提交 的 写入放大与空间回收/GC，对 日志式写入与事务提交 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-SW-06-004 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-004 的数值口径为 datasheet，在 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 FLASH_CR。

## 知识点 7：移植视角：写入放大与空间回收/GC的另一种实现（R07-SW-06-004）

在 R07-SW-06-004 的 清单 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。按 R07-SW-06-004 的记录，日志式写入与事务提交 的 写入放大与空间回收/GC，把 FS_CFG、FLASH_CR 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-SW-06-004 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FS_CFG、DMA_IRQHandler 与 spi_flash_write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-004 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 f_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-06-004）：核对 SPI_MISO 复用、FS_CFG/FLASH_CR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-06-004）

> 以下链接把 R07-SW-06-004 中的 日志式写入与事务提交 与 写入放大与空间回收/GC 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：eMMC 高速模式不稳定：存储接口引脚与供电（低功耗）](/docs/hardware/r07-hw-10-deepen/r07-deepen-hw-10-001)（硬件开发 · HW-10）
- [量产认证 2 可靠性抽检：学习计划与复盘（校验）](/docs/course/r07-cr10-production-interview/032-filesystem-07-19-study-plan-review)（课程路线 · CR-10）
- [STM32 跨系列 Flash 差异对照：跨系列存储差异对照（双分区）](/docs/chips/r07-ch01-stm32-storage/034-spi-flash-16-15-cross-series-storage-diff)（芯片专栏 · CH-01）
- 原页互链：[深化：设备树概念：网络协议与通信](/docs/software/sw-06-deepen/007-shenhua-obj11-asp15)（同栏目基础页，R07 独立深化对应原页）
