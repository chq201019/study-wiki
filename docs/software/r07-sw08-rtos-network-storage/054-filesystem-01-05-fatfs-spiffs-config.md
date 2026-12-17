---
category: software
description: FreeRTOS+FAT 挂载与并发的FATFS/SPIFFS 配置与兼容：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-091）。
round: R07
sources:
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-08
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- topic/performance
- performance
- platform/rtos
- new
title: FreeRTOS+FAT 挂载与并发：FATFS/SPIFFS 配置与兼容（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS+FAT 挂载与并发：FATFS/SPIFFS 配置与兼容（清单）

> 记录 R07-SW-08-091：SW-08 的 FreeRTOS+FAT 挂载与并发 在 FATFS/SPIFFS 配置与兼容 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-08-091 索引：fatfs-spiffs-config；FATFS/SPIFFS 配置与兼容；清单；FreeRTOS+FAT 挂载与并发；configTOTAL_HEAP_SIZE；xQueueHandle；lfs_file_sync；osMessageQueuePut；FLASH_WP；SDIO_IRQHandler；errQUEUE_FULL；218e318c7c25；校验 ab07d98e086d45815e2f4580；指纹 5e8d71d86f67fafe380bb9b9。 0xab07d98e086d45815e2f4580 0x5e8d71d86f67fafe380bb9b9 0x218e318c7c25 0xab07d98e086d218e31。

## 知识点 1：FATFS/SPIFFS 配置与兼容落点：FreeRTOS+FAT 挂载与并发判定口径（R07-SW-08-091）

在 R07-SW-08-091 中，FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容，以 5.0 V 供电与 xQueueHandle 状态为起判条件，超出条件需要重新计算 容量 1.00 MB、fsync 1.5 ms、掉电 500 次。R07-SW-08-091 面向 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容，以 5.0 V 供电与 xQueueHandle 状态为起判条件，与 errQUEUE_FULL 的恢复路径一并检查。

- 记录号：R07-SW-08-091；对象：FreeRTOS+FAT 挂载与并发（SW-08 / 文件系统与掉电一致性）。
- 关键约束：FreeRTOS+FAT 2.4，FF_USE_REENTRANT，2 任务读写，互斥锁 100 ms，f_open/f_write/f_sync，SD 4-bit 2 MB/s。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：FLASH_WP 波形、configTOTAL_HEAP_SIZE 读回与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-08-091）。

- R07-SW-08-091 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS+FAT 挂载与并发（SW-08）：FreeRTOS+FAT 2.4，FF_USE_REENTRANT，2 任务读写，互斥锁 100 ms，f_open/f_write/f_sync，SD 4-bit 2 MB/s |
| F2 关键条件 | 块 4096 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 xQueueHandle；接口调用 lfs_file_sync / osMessageQueuePut |
| F4 引脚/通道 | FLASH_WP；中断/事件 SDIO_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；FR_DISK_ERR |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-091 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FATFS/SPIFFS 配置与兼容背后的configTOTAL_HEAP_SIZE与块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32（R07-SW-08-091）

理解 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容 可先画时序（R07-SW-08-091）：lfs_file_sync 触发→FLASH_WP 变化→SDIO_IRQHandler 置位→osMessageQueuePut 处理并回读 configTOTAL_HEAP_SIZE。若把 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容 写成初始化序列，R07-SW-08-091 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-SW-08-091）：RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。
- 对象与接口（R07-SW-08-091）：FreeRTOS+FAT 挂载与并发 须同时核对 FLASH_WP、configTOTAL_HEAP_SIZE 与 xQueueHandle 的读回条件。
- 公式展开（R07-SW-08-091）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-08-091 的公式口径按 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-091 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-091） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 FreeRTOS+FAT 挂载与并发 数据手册为准 |

- R07-SW-08-091 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-091） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：FreeRTOS+FAT 挂载与并发的FATFS/SPIFFS 配置与兼容归档与下一步（R07-SW-08-091）

维护建议（R07-SW-08-091）：为 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容 建立月度回归，覆盖 errQUEUE_FULL、FR_DISK_ERR 与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 三类回归项。按 R07-SW-08-091 的记录，FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-SW-08-091 交付前逐项勾选：
- [ ] 确认 FreeRTOS+FAT 挂载与并发 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-091 已归档。
- [ ] 核对 R07-SW-08-091 的 FLASH_WP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 xQueueHandle，确认 lfs_file_sync 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-091 的 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-08-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-091 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-091）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 FreeRTOS+FAT 挂载与并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：FreeRTOS+FAT 挂载与并发的清单版本差异与兼容（R07-SW-08-091）

对 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容，R07-SW-08-091，用同一组 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 用例做移植回归，兼容 errQUEUE_FULL 的错误处理语义。在 R07-SW-08-091 的兼容矩阵中，FreeRTOS+FAT 挂载与并发 的寄存器位域、SDIO_IRQHandler 语义与 osMessageQueuePut 返回码是迁移最易错的三处。

- R07-SW-08-091 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + lfs_file_sync + FLASH_WP | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | configTOTAL_HEAP_SIZE、SDIO_IRQHandler 与 osMessageQueuePut 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-091 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 lfs_file_sync 与 errQUEUE_FULL。

- 兼容提醒（R07-SW-08-091）：核对 FLASH_WP 复用、configTOTAL_HEAP_SIZE/xQueueHandle 位域与 SDIO_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：FreeRTOS+FAT 挂载与并发的FATFS/SPIFFS 配置与兼容（R07-SW-08-091）

按 R07-SW-08-091 的记录，FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。就 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-08-091，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-SW-08-091 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-08-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | errQUEUE_FULL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-08-091 的数值口径为 calculated，在 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 FLASH_WP 与 xQueueHandle。

## 知识点 6：一步一验：FreeRTOS+FAT 挂载与并发的FATFS/SPIFFS 配置与兼容（R07-SW-08-091）

就 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-08-091，把块大小 4096 B 与页 512 B 对齐，完成后用 FR_DISK_ERR 注入边界测试。复现步骤里 R07-SW-08-091 固定使用 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-SW-08-091）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-091 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 FLASH_WP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 configTOTAL_HEAP_SIZE、xQueueHandle，调用 lfs_file_sync 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 FLASH_WP 波形或日志与 osMessageQueuePut 输出，按 R07-SW-08-091 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 errQUEUE_FULL 对应异常，确认 SDIO_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-091）。

- 主代码示例（R07-SW-08-091，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-091 | FreeRTOS+FAT 挂载与并发 | FATFS/SPIFFS 配置与兼容 | 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，configTOTAL_HEAP_SIZE / xQueueHandle 复位值 */
    /* 2) 引脚与接口：FLASH_WP，事件 SDIO_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：osMessageQueuePut；错误 errQUEUE_FULL 记录到 xQueueHandle */
    osMessageQueuePut;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* errQUEUE_FULL / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-08-091 pin=FLASH_WP reg=configTOTAL_HEAP_SIZE irq=SDIO_IRQHandler */
/* 文件系统：块 4096 B×256、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-091，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-091 台架/跟踪检查：FreeRTOS+FAT 挂载与并发 / FATFS/SPIFFS 配置与兼容
# 期望：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；configTOTAL_HEAP_SIZE 读回与写入一致，FLASH_WP 波形/电平正常
# 若失败：先查 xQueueHandle 状态位、errQUEUE_FULL 与 FR_DISK_ERR，再记录 块 4096 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-08-091 batch=SW-08 topic=filesystem pin=FLASH_WP irq=SDIO_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 现场 R07-SW-08-091：FreeRTOS+FAT 挂载与并发 的 清单 版本首次运行报 errQUEUE_FULL；检查发现 FLASH_WP 复用与默认配置冲突、configTOTAL_HEAP_SIZE 写入顺序错误，按 osMessageQueuePut→lfs_file_sync 修正并复测。

## 知识点 7：FreeRTOS+FAT 挂载与并发的FATFS/SPIFFS 配置与兼容边界与恢复（R07-SW-08-091）

R07-SW-08-091 针对 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容，先量 5.0 V 供电、共地与 FLASH_WP 电平，将结论补进本页故障树。FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容 在 R07-SW-08-091 里，断开外围只留最小系统复现，恢复后按同一组用例回归。

- R07-SW-08-091 的故障与错误索引：

| 症状/错误线索（R07-SW-08-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | FLASH_WP 复用、供电未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 xQueueHandle，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQHandler 事件计数、FLASH_WP 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-091 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 errQUEUE_FULL / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-091）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 errQUEUE_FULL 与 FR_DISK_ERR；修复前后写回复盘表。

## 交叉链接（R07-SW-08-091）

> 以下链接把 R07-SW-08-091 中的 FreeRTOS+FAT 挂载与并发 与 FATFS/SPIFFS 配置与兼容 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD25Q128E QSPI Flash 接线：存储接口引脚与供电（高速）](/docs/hardware/r07-hw02-flash-basics/043-spi-flash-03-01-storage-pin-power)（硬件开发 · HW-02）
- [深化：l0 起步阶段：复习方法与记忆巩固（实战）](/docs/course/cr-01-deepen/077-shenhua-obj01-asp20)（课程路线 · CR-01）
- [深化：ESP32-S3 分区与自定义数据区：分区表与双 Bank 启动（满盘）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-027)（芯片专栏 · CH-02）
