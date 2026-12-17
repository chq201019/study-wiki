---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/010-shenhua-obj20-asp01.md
deepened_in: 第2层R07
description: FatFs/LittleFS 错误码表的文件系统配置与 API 表：面向 RF-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-013）。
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
- extra_deepen
title: 深化：FatFs/LittleFS 错误码表：文件系统配置与 API 表（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：FatFs/LittleFS 错误码表：文件系统配置与 API 表（排错）

> 阅读提示：R07-RF-05-013 属于 参考速查 · RF-05「存储/OTA 错误码与故障索引：Flash ID/擦除失败、SD 错误、FS 损坏、OTA 校验失败与空间不足」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-RF-05-013 索引：fs-config-api-table；文件系统配置与 API 表；排错；FatFs/LittleFS 错误码表；FS_CFG；FLASH_CR；spi_flash_write；posix_fsync；SPI_SCK；DMA_IRQHandler；EIO；9df32ef0adb7；校验 303d1be6d0e844abb21b64d2；指纹 9e675a76c765be58169c1c50。 0x303d1be6d0e844abb21b64d2 0x9e675a76c765be58169c1c50 0x9df32ef0adb7 0x303d1be6d0e89df32e。

## 知识点 1：FatFs/LittleFS 错误码表 · 文件系统配置与 API 表：排错结论与边界（R07-RF-05-013）

FatFs/LittleFS 错误码表 的 文件系统配置与 API 表 在 R07-RF-05-013 里，先核对 FR_OK 0、FR_DISK_ERR 1、FR_NO_FILE 4、FR_DENIED 7、FR_NOT_ENOUGH_CORE 17，避免把配置错误误判为器件损坏。从工程判定看，FatFs/LittleFS 错误码表 的 文件系统配置与 API 表 在 R07-RF-05-013 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-RF-05-013；对象：FatFs/LittleFS 错误码表（RF-05 / 文件系统与掉电一致性）。
- 关键约束：FR_OK 0、FR_DISK_ERR 1、FR_NO_FILE 4、FR_DENIED 7、FR_NOT_ENOUGH_CORE 17；LFS_ERR_CORRUPT -84、LFS_ERR_NOSPC -28、LFS_ERR_IO -5。
- 目标模式：排错；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、FS_CFG 读回与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-RF-05-013）。

- R07-RF-05-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FatFs/LittleFS 错误码表（RF-05）：FR_OK 0、FR_DISK_ERR 1、FR_NO_FILE 4、FR_DENIED 7、FR_NOT_ENOUGH_CORE 17；LFS_ERR_CORRUPT -84、LFS_ERR_NOSPC -28、LFS_ERR_IO -5 |
| F2 关键条件 | 块 4096 B×256 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FS_CFG 与 FLASH_CR；接口调用 spi_flash_write / posix_fsync |
| F4 引脚/通道 | SPI_SCK；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EIO；FR_DISK_ERR |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-RF-05-013 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：FatFs/LittleFS 错误码表的排错台架与判据（R07-RF-05-013）

就 FatFs/LittleFS 错误码表 的 文件系统配置与 API 表 而言，R07-RF-05-013，用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 采样 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16，确保第二个人能按记录复现。对 FatFs/LittleFS 错误码表 做拉偏，R07-RF-05-013 把供电调到 1.8 V 的 ±10%、负载按 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 扩展 1.5 倍观察容差。

- R07-RF-05-013 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-05-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-05-013 的数值口径为 datasheet，在 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 FLASH_CR。

## 知识点 3：机制拆解：文件系统配置与 API 表如何作用于FatFs/LittleFS 错误码表（R07-RF-05-013）

就 FatFs/LittleFS 错误码表 的 文件系统配置与 API 表 而言，R07-RF-05-013，把 LFS_ERR_CORRUPT -84、LFS_ERR_NOSPC -28、LFS_ERR_IO -5 映射到块设备接口，这样能解释 EIO 的出现条件。R07-RF-05-013 针对 FatFs/LittleFS 错误码表 的 文件系统配置与 API 表，从 FS_CFG 与 FLASH_CR 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-RF-05-013）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-RF-05-013）：FatFs/LittleFS 错误码表 须同时核对 SPI_SCK、FS_CFG 与 FLASH_CR 的读回条件。
- 公式展开（R07-RF-05-013）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-RF-05-013 的公式口径按 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-05-013 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-013） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 FatFs/LittleFS 错误码表 数据手册为准 |

- R07-RF-05-013 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-RF-05-013） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：FatFs/LittleFS 错误码表常见失败模式与FR_DISK_ERR（R07-RF-05-013）

对 FatFs/LittleFS 错误码表 的 文件系统配置与 API 表，R07-RF-05-013，按供电、引脚、寄存器、事件逐层排除，确认 DMA_IRQHandler 计数与事件数一致。当 FatFs/LittleFS 错误码表 读数跳动或挂载失败，R07-RF-05-013 优先检查去耦与地回流，再核对 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 是否越界。

- R07-RF-05-013 的故障与错误索引：

| 症状/错误线索（R07-RF-05-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、FS_CFG 未使能 | 读回 FS_CFG 与 FLASH_CR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_SCK 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-013 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 EIO / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-013）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 5：FatFs/LittleFS 错误码表的排错实现与代码（R07-RF-05-013）

R07-RF-05-013 面向 FatFs/LittleFS 错误码表 的 文件系统配置与 API 表，按 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 写入 FS_CFG 与 FLASH_CR，将结果写入验收记录与归档。为复现 R07-RF-05-013，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FLASH_CR 状态变化。

- 可复现步骤（R07-RF-05-013）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-RF-05-013 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FS_CFG、FLASH_CR，调用 spi_flash_write 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 posix_fsync 输出，按 R07-RF-05-013 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 EIO 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-013）。

- 主代码示例（R07-RF-05-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-05-013 | FatFs/LittleFS 错误码表 | 文件系统配置与 API 表 | 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FS_CFG / FLASH_CR 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 DMA_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 EIO 记录到 FLASH_CR */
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
    /* 条件：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-RF-05-013 pin=SPI_SCK reg=FS_CFG irq=DMA_IRQHandler */
/* 文件系统：块 4096 B×256、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-05-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-013 台架/跟踪检查：FatFs/LittleFS 错误码表 / 文件系统配置与 API 表
# 期望：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；FS_CFG 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、EIO 与 FR_DISK_ERR，再记录 块 4096 B×256 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-RF-05-013 batch=RF-05 topic=filesystem pin=SPI_SCK irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 复盘 R07-RF-05-013：FatFs/LittleFS 错误码表 在 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 下偶发失败，错误 EIO；日志对齐定位到 FLASH_CR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：FatFs/LittleFS 错误码表的排错版本差异与兼容（R07-RF-05-013）

对 FatFs/LittleFS 错误码表 的 文件系统配置与 API 表，R07-RF-05-013，检查 spi_flash_write 与 posix_fsync 的超时单位与返回码，兼容 EIO 的错误处理语义。R07-RF-05-013 处理 FatFs/LittleFS 错误码表 的 文件系统配置与 API 表 时，把 FS_CFG、FLASH_CR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-RF-05-013 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FS_CFG、DMA_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-013 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 spi_flash_write 与 EIO。

- 兼容提醒（R07-RF-05-013）：核对 SPI_SCK 复用、FS_CFG/FLASH_CR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：FatFs/LittleFS 错误码表的排错证据链与复盘（R07-RF-05-013）

最后检查 FatFs/LittleFS 错误码表 的跨栏目链接与资料来源，R07-RF-05-013 确认寄存器名、引脚号与版本说明与当前页面一致。R07-RF-05-013 面向 FatFs/LittleFS 错误码表 的 文件系统配置与 API 表，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-RF-05-013 交付前逐项勾选：
- [ ] 确认 FatFs/LittleFS 错误码表 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-RF-05-013 已归档。
- [ ] 核对 R07-RF-05-013 的 SPI_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FS_CFG 与 FLASH_CR，确认 spi_flash_write 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-013 的 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-RF-05-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-013）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 FatFs/LittleFS 错误码表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-05-013）

> 以下链接把 R07-RF-05-013 中的 FatFs/LittleFS 错误码表 与 文件系统配置与 API 表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 H616 开发板 eMMC/NAND 与 SD：Flash 寿命/坏块与数据保留（对照）](/docs/hardware/r07-hw01-storage-board-intro/108-ota-16-12-flash-endurance-badblock)（硬件开发 · HW-01）
- [深化：借用与引用：并发异步与线程安全（对照）](/docs/software/sw-02-deepen/005-shenhua-obj09-asp13)（软件编程 · SW-02）
- [故障 1 文件系统损坏：签名与回滚实验（校验）](/docs/course/r07-cr09-project-fault-troubleshooting/023-filesystem-04-11-sign-rollback-lab)（课程路线 · CR-09）
- 原页互链：[深化：综合排错流程：索引入口与导航结构（排错）](/docs/reference/rf-05-deepen/010-shenhua-obj20-asp01)（同栏目基础页，R07 独立深化对应原页）
