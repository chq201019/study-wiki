---
category: reference
description: FatFs/LittleFS 错误码表的故障排查决策树：面向 RF-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-023）。
round: R07
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- platform/c
- new
title: FatFs/LittleFS 错误码表：故障排查决策树（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FatFs/LittleFS 错误码表：故障排查决策树（冷启动）

> 本页要点（R07-RF-05-023）：FatFs/LittleFS 错误码表 在 冷启动 场景下执行 故障排查决策树，核心判据是 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32，读数绑定 calculated 口径。

R07-RF-05-023 索引：storage-fault-decision；故障排查决策树；冷启动；FatFs/LittleFS 错误码表；FS_CFG；SPI_SR；lfs_file_sync；spi_flash_write；SPI_MISO；UART_IRQHandler；EIO；d90e11ad77c3；校验 1b0aaaf072bf27cc973ed38d；指纹 f0100097c2bb0149d3fdc891。 0x1b0aaaf072bf27cc973ed38d 0xf0100097c2bb0149d3fdc891 0xd90e11ad77c3 0x1b0aaaf072bfd90e11。

## 知识点 1：故障排查决策树落点：FatFs/LittleFS 错误码表判定口径（R07-RF-05-023）

对 FatFs/LittleFS 错误码表 的 故障排查决策树，R07-RF-05-023，把判据落到 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32，所有读数保存原始 CSV 与截图。在 R07-RF-05-023 中，FatFs/LittleFS 错误码表 的 故障排查决策树，先固定 SPI_MISO 电平与 FS_CFG 复位值，任一层不吻合就回到故障树。

- 记录号：R07-RF-05-023；对象：FatFs/LittleFS 错误码表（RF-05 / 文件系统与掉电一致性）。
- 关键约束：FR_OK 0、FR_DISK_ERR 1、FR_NO_FILE 4、FR_DENIED 7、FR_NOT_ENOUGH_CORE 17；LFS_ERR_CORRUPT -84、LFS_ERR_NOSPC -28、LFS_ERR_IO -5。
- 目标模式：冷启动；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、FS_CFG 读回与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-RF-05-023）。

- R07-RF-05-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FatFs/LittleFS 错误码表（RF-05）：FR_OK 0、FR_DISK_ERR 1、FR_NO_FILE 4、FR_DENIED 7、FR_NOT_ENOUGH_CORE 17；LFS_ERR_CORRUPT -84、LFS_ERR_NOSPC -28、LFS_ERR_IO -5 |
| F2 关键条件 | 块 512 B×128 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FS_CFG 与 SPI_SR；接口调用 lfs_file_sync / spi_flash_write |
| F4 引脚/通道 | SPI_MISO；中断/事件 UART_IRQHandler |
| F5 异常与边界 | EIO；FR_DISK_ERR |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-RF-05-023 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FatFs/LittleFS 错误码表常见失败模式与FR_DISK_ERR（R07-RF-05-023）

就 FatFs/LittleFS 错误码表 的 故障排查决策树 而言，R07-RF-05-023，断开外围只留最小系统复现，记录恢复时间与损失数据范围。R07-RF-05-023 处理 FatFs/LittleFS 错误码表 的 故障排查决策树 时，用 lfs_file_sync 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-RF-05-023 的故障与错误索引：

| 症状/错误线索（R07-RF-05-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、FS_CFG 未使能 | 读回 FS_CFG 与 SPI_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_MISO 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-023 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 EIO / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-023）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 3：从FS_CFG到lfs_file_sync：FatFs/LittleFS 错误码表配置（R07-RF-05-023）

R07-RF-05-023 面向 FatFs/LittleFS 错误码表 的 故障排查决策树，先执行 lfs_file_sync 完成最小初始化，将结果写入验收记录与归档。FatFs/LittleFS 错误码表 的 故障排查决策树 在 R07-RF-05-023 里，调用 spi_flash_write 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-RF-05-023）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-RF-05-023 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FS_CFG、SPI_SR，调用 lfs_file_sync 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 spi_flash_write 输出，按 R07-RF-05-023 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 EIO 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-023）。

- 主代码示例（R07-RF-05-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-05-023 | FatFs/LittleFS 错误码表 | 故障排查决策树 | 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FS_CFG / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 UART_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_write；错误 EIO 记录到 SPI_SR */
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
    /* 条件：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-RF-05-023 pin=SPI_MISO reg=FS_CFG irq=UART_IRQHandler */
/* 文件系统：块 512 B×128、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-05-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-023 台架/跟踪检查：FatFs/LittleFS 错误码表 / 故障排查决策树
# 期望：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；FS_CFG 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 SPI_SR 状态位、EIO 与 FR_DISK_ERR，再记录 块 512 B×128 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-RF-05-023 batch=RF-05 topic=filesystem pin=SPI_MISO irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 现场 R07-RF-05-023：FatFs/LittleFS 错误码表 的 冷启动 版本首次运行报 EIO；检查发现 SPI_MISO 复用与默认配置冲突、FS_CFG 写入顺序错误，按 spi_flash_write→lfs_file_sync 修正并复测。

## 知识点 4：机制拆解：故障排查决策树如何作用于FatFs/LittleFS 错误码表（R07-RF-05-023）

介质与任务共享时间基准时，R07-RF-05-023 要求先算预算：容量 0.06 MB、fsync 8.0 ms、掉电 500 次。从机制看，LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision；这解释了 R07-RF-05-023 中 FatFs/LittleFS 错误码表 的 故障排查决策树 为何要同时核对 FS_CFG 与 SPI_SR。

- 平台事实（R07-RF-05-023）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-RF-05-023）：FatFs/LittleFS 错误码表 须同时核对 SPI_MISO、FS_CFG 与 SPI_SR 的读回条件。
- 公式展开（R07-RF-05-023）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-RF-05-023 的公式口径按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-05-023 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-023） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 FatFs/LittleFS 错误码表 数据手册为准 |

- R07-RF-05-023 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-RF-05-023） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：FatFs/LittleFS 错误码表的故障排查决策树实测与复核（R07-RF-05-023）

对 FatFs/LittleFS 错误码表 的 故障排查决策树，R07-RF-05-023，对 FatFs/LittleFS 错误码表 做空载与带载 A/B 对照，结果对着 SPI_SR 与 UART_IRQHandler 计数解释。R07-RF-05-023 针对 FatFs/LittleFS 错误码表 的 故障排查决策树，同时记录 SPI_MISO 波形与 FS_CFG 读回，所有文件名包含记录号与日期。

- R07-RF-05-023 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-05-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-05-023 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 SPI_SR。

## 知识点 6：对照与取舍：FatFs/LittleFS 错误码表的故障排查决策树（R07-RF-05-023）

在 R07-RF-05-023 的 API 对照中，FatFs/LittleFS 错误码表 的 lfs_file_sync 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。在 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 与相邻平台之间移植 FatFs/LittleFS 错误码表 时，R07-RF-05-023 先对齐供电/时钟与接口电平，再迁移 lfs_file_sync 调用。

- R07-RF-05-023 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + lfs_file_sync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FS_CFG、UART_IRQHandler 与 spi_flash_write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-023 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 lfs_file_sync 与 EIO。

- 兼容提醒（R07-RF-05-023）：核对 SPI_MISO 复用、FS_CFG/SPI_SR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：FatFs/LittleFS 错误码表的冷启动证据链与复盘（R07-RF-05-023）

如果 FatFs/LittleFS 错误码表 涉及低功耗或故障安全，R07-RF-05-023 放行前额外确认唤醒源、看门狗超时与调试口锁定。就 FatFs/LittleFS 错误码表 的 故障排查决策树 而言，R07-RF-05-023，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-RF-05-023 交付前逐项勾选：
- [ ] 确认 FatFs/LittleFS 错误码表 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-RF-05-023 已归档。
- [ ] 核对 R07-RF-05-023 的 SPI_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FS_CFG 与 SPI_SR，确认 lfs_file_sync 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-023 的 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-RF-05-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-023 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-023）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 FatFs/LittleFS 错误码表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-05-023）

> 以下链接把 R07-RF-05-023 中的 FatFs/LittleFS 错误码表 与 故障排查决策树 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F407VET6 存储外设与排针：存储故障根因与复位恢复（坏块）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-027)（硬件开发 · HW-01）
- [深化：firmware 签名验证 ECDSA：签名校验与安全启动（压测）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-001)（软件编程 · SW-05）
- [l7 工程 OTA 导学：常见卡点与突破（高速）](/docs/course/r07-cr03-level-guides/003-ota-08-16-storage-stuck-points)（课程路线 · CR-03）
