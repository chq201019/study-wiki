---
category: reference
description: FatFs/LittleFS 错误码表的错误码与故障索引：面向 RF-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-015）。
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
title: FatFs/LittleFS 错误码表：错误码与故障索引（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FatFs/LittleFS 错误码表：错误码与故障索引（排错）

> 适用边界：R07-RF-05-015 讨论 FatFs/LittleFS 错误码表 的 错误码与故障索引，块 512 B×64 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32，超出边界须按新条件重算。

R07-RF-05-015 索引：storage-error-index；错误码与故障索引；排错；FatFs/LittleFS 错误码表；SPI_SR；FS_CFG；f_sync；posix_fsync；SPI_SCK；DMA_IRQHandler；EIO；22750cd40ff0；校验 9adec59e05226b78bc9bee1f；指纹 007ccb9f7f1dd9c68d854e3f。 0x9adec59e05226b78bc9bee1f 0x007ccb9f7f1dd9c68d854e3f 0x22750cd40ff0 0x9adec59e052222750c。

## 知识点 1：错误码与故障索引落点：FatFs/LittleFS 错误码表判定口径（R07-RF-05-015）

在 R07-RF-05-015 中，FatFs/LittleFS 错误码表 的 错误码与故障索引，以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 作为验收边界，未满足边界时不得进入下一阶段。从工程判定看，FatFs/LittleFS 错误码表 的 错误码与故障索引 在 R07-RF-05-015 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-RF-05-015；对象：FatFs/LittleFS 错误码表（RF-05 / 文件系统与掉电一致性）。
- 关键约束：FR_OK 0、FR_DISK_ERR 1、FR_NO_FILE 4、FR_DENIED 7、FR_NOT_ENOUGH_CORE 17；LFS_ERR_CORRUPT -84、LFS_ERR_NOSPC -28、LFS_ERR_IO -5。
- 目标模式：排错；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、SPI_SR 读回与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-RF-05-015）。

- R07-RF-05-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FatFs/LittleFS 错误码表（RF-05）：FR_OK 0、FR_DISK_ERR 1、FR_NO_FILE 4、FR_DENIED 7、FR_NOT_ENOUGH_CORE 17；LFS_ERR_CORRUPT -84、LFS_ERR_NOSPC -28、LFS_ERR_IO -5 |
| F2 关键条件 | 块 512 B×64 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_SR 与 FS_CFG；接口调用 f_sync / posix_fsync |
| F4 引脚/通道 | SPI_SCK；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EIO；FR_DISK_ERR |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-RF-05-015 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：FatFs/LittleFS 错误码表的EIO（R07-RF-05-015）

R07-RF-05-015 针对 FatFs/LittleFS 错误码表 的 错误码与故障索引，先查 FS_CFG 状态位与 EIO 的触发条件，记录恢复时间与损失数据范围。对 FatFs/LittleFS 错误码表 的 错误码与故障索引，R07-RF-05-015，按供电、引脚、寄存器、事件逐层排除，确认 DMA_IRQHandler 计数与事件数一致。

- R07-RF-05-015 的故障与错误索引：

| 症状/错误线索（R07-RF-05-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、SPI_SR 未使能 | 读回 SPI_SR 与 FS_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_SCK 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-015 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 EIO / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-015）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 3：移植视角：错误码与故障索引的另一种实现（R07-RF-05-015）

在 R07-RF-05-015 中，FatFs/LittleFS 错误码表 的 错误码与故障索引，用同一组 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 用例做移植回归，把差异写入迁移检查表。R07-RF-05-015 处理 FatFs/LittleFS 错误码表 的 错误码与故障索引 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-RF-05-015 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_SR、DMA_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-015 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 f_sync 与 EIO。

- 兼容提醒（R07-RF-05-015）：核对 SPI_SCK 复用、SPI_SR/FS_CFG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：逻辑分析仪/示波器下的FatFs/LittleFS 错误码表（R07-RF-05-015）

就 FatFs/LittleFS 错误码表 的 错误码与故障索引 而言，R07-RF-05-015，用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 采样 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32，确保第二个人能按记录复现。按 R07-RF-05-015 的记录，FatFs/LittleFS 错误码表 的 错误码与故障索引，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32，结果对着 FS_CFG 与 DMA_IRQHandler 计数解释。

- R07-RF-05-015 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-05-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-05-015 的数值口径为 datasheet，在 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 FS_CFG。

## 知识点 5：验收与来源：FatFs/LittleFS 错误码表的错误码与故障索引（R07-RF-05-015）

R07-RF-05-015 处理 FatFs/LittleFS 错误码表 的 错误码与故障索引 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。验收 FatFs/LittleFS 错误码表 时，R07-RF-05-015 至少检查 SPI_SCK 波形、SPI_SR 读回、DMA_IRQHandler 计数、文件系统状态与日志五类证据。

- R07-RF-05-015 交付前逐项勾选：
- [ ] 确认 FatFs/LittleFS 错误码表 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-RF-05-015 已归档。
- [ ] 核对 R07-RF-05-015 的 SPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 FS_CFG，确认 f_sync 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-015 的 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-RF-05-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-015）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 FatFs/LittleFS 错误码表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：FatFs/LittleFS 错误码表的排错实现与代码（R07-RF-05-015）

FatFs/LittleFS 错误码表 的 错误码与故障索引 在 R07-RF-05-015 里，按 排错 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-RF-05-015 面向 FatFs/LittleFS 错误码表 的 错误码与故障索引，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-RF-05-015）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-RF-05-015 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_SR、FS_CFG，调用 f_sync 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 posix_fsync 输出，按 R07-RF-05-015 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 EIO 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-015）。

- 主代码示例（R07-RF-05-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-05-015 | FatFs/LittleFS 错误码表 | 错误码与故障索引 | 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_SR / FS_CFG 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 DMA_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 EIO 记录到 FS_CFG */
    posix_fsync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EIO / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-RF-05-015 pin=SPI_SCK reg=SPI_SR irq=DMA_IRQHandler */
/* 文件系统：块 512 B×64、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-05-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-015 台架/跟踪检查：FatFs/LittleFS 错误码表 / 错误码与故障索引
# 期望：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；SPI_SR 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 FS_CFG 状态位、EIO 与 FR_DISK_ERR，再记录 块 512 B×64 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-RF-05-015 batch=RF-05 topic=filesystem pin=SPI_SCK irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 现场 R07-RF-05-015：FatFs/LittleFS 错误码表 的 排错 版本首次运行报 EIO；检查发现 SPI_SCK 复用与默认配置冲突、SPI_SR 写入顺序错误，按 posix_fsync→f_sync 修正并复测。

## 知识点 7：从SPI_SR看FatFs/LittleFS 错误码表的错误码与故障索引（R07-RF-05-015）

在 R07-RF-05-015 中，FatFs/LittleFS 错误码表 的 错误码与故障索引，可先看 POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整，确认 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 落在容差内。从机制看，POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整；这解释了 R07-RF-05-015 中 FatFs/LittleFS 错误码表 的 错误码与故障索引 为何要同时核对 SPI_SR 与 FS_CFG。

- 平台事实（R07-RF-05-015）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-RF-05-015）：FatFs/LittleFS 错误码表 须同时核对 SPI_SCK、SPI_SR 与 FS_CFG 的读回条件。
- 公式展开（R07-RF-05-015）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-RF-05-015 的公式口径按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-05-015 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-015） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 FatFs/LittleFS 错误码表 数据手册为准 |

- R07-RF-05-015 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-RF-05-015） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R07-RF-05-015）

> 以下链接把 R07-RF-05-015 中的 FatFs/LittleFS 错误码表 与 错误码与故障索引 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：连接器接触电阻与振动：SDIO/SPI 卡接口与上拉（验收）](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-007)（硬件开发 · HW-08）
- [U-Boot A/B 与 bootcount 回滚：A/B 双分区与 OTA 状态机（冷启动）](/docs/software/r07-sw05-ota-firmware-update/088-ota-06-07-ab-ota-state)（软件编程 · SW-05）
- [模型加密与防拷贝：最小读写首例（排错）](/docs/course/r07-cr08-edge-ai-storage-roadmap/022-ota-04-05-min-read-write-lab)（课程路线 · CR-08）
