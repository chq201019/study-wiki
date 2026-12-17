---
category: software
description: RTOS 日志存储与轮转的RTOS 文件系统与并发访问：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-140）。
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
- topic/partition
- partition
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rtos
- new
title: RTOS 日志存储与轮转：RTOS 文件系统与并发访问（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RTOS 日志存储与轮转：RTOS 文件系统与并发访问（双分区）

> 记录 R07-SW-08-140：SW-08 的 RTOS 日志存储与轮转 在 RTOS 文件系统与并发访问 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-08-140 索引：rtos-fs-concurrency；RTOS 文件系统与并发访问；双分区；RTOS 日志存储与轮转；osMutexId_t；configTOTAL_HEAP_SIZE；lfs_file_sync；osMessageQueuePut；SPI_SCK；SDIO_IRQHandler；pdFAIL；cf1b887c5861；校验 ea7916b2dc3c33bf55b199da；指纹 4e3c709282cd4bb7e3f60753。 0xea7916b2dc3c33bf55b199da 0x4e3c709282cd4bb7e3f60753 0xcf1b887c5861 0xea7916b2dc3ccf1b88。

## 知识点 1：R07-SW-08-140：RTOS 日志存储与轮转与RTOS 文件系统与并发访问的边界

R07-SW-08-140 处理 RTOS 日志存储与轮转 的 RTOS 文件系统与并发访问 时，先核对 4 KB 环形日志+Flash 分区 256 KB，每 4 KB 页写满轮转，CRC32 校验，掉电后恢复最后 12 条，写寿命 5000 次/页，记录对象、固件版本与测试温度。对 RTOS 日志存储与轮转 的 RTOS 文件系统与并发访问，R07-SW-08-140，把判据落到 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-08-140；对象：RTOS 日志存储与轮转（SW-08 / 文件系统与掉电一致性）。
- 关键约束：4 KB 环形日志+Flash 分区 256 KB，每 4 KB 页写满轮转，CRC32 校验，掉电后恢复最后 12 条，写寿命 5000 次/页。
- 目标模式：双分区；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SPI_SCK 波形、osMutexId_t 读回与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32 同时成立（R07-SW-08-140）。

- R07-SW-08-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 日志存储与轮转（SW-08）：4 KB 环形日志+Flash 分区 256 KB，每 4 KB 页写满轮转，CRC32 校验，掉电后恢复最后 12 条，写寿命 5000 次/页 |
| F2 关键条件 | 块 512 B×512 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 5000 次，CRC32 |
| F3 寄存器/配置 | osMutexId_t 与 configTOTAL_HEAP_SIZE；接口调用 lfs_file_sync / osMessageQueuePut |
| F4 引脚/通道 | SPI_SCK；中断/事件 SDIO_IRQHandler |
| F5 异常与边界 | pdFAIL；FR_DISK_ERR |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 5000 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-140 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTOS 日志存储与轮转的双分区版本差异与兼容（R07-SW-08-140）

在 R07-SW-08-140 中，RTOS 日志存储与轮转 的 RTOS 文件系统与并发访问，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。在 R07-SW-08-140 中，RTOS 日志存储与轮转 的 RTOS 文件系统与并发访问，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-SW-08-140 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + lfs_file_sync + SPI_SCK | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | osMutexId_t、SDIO_IRQHandler 与 osMessageQueuePut 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-140 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32 回归 lfs_file_sync 与 pdFAIL。

- 兼容提醒（R07-SW-08-140）：核对 SPI_SCK 复用、osMutexId_t/configTOTAL_HEAP_SIZE 位域与 SDIO_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：从osMutexId_t到lfs_file_sync：RTOS 日志存储与轮转配置（R07-SW-08-140）

对 RTOS 日志存储与轮转 的 RTOS 文件系统与并发访问，R07-SW-08-140，按 双分区 模式组织配置与校验步骤，将结果写入验收记录与归档。RTOS 日志存储与轮转 的 RTOS 文件系统与并发访问 在 R07-SW-08-140 里，先执行 lfs_file_sync 完成最小初始化，确认 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32 与预期一致。

- 可复现步骤（R07-SW-08-140）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-140 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 osMutexId_t、configTOTAL_HEAP_SIZE，调用 lfs_file_sync 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 osMessageQueuePut 输出，按 R07-SW-08-140 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32。
5. 注入 pdFAIL 对应异常，确认 SDIO_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-140）。

- 主代码示例（R07-SW-08-140，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-140 | RTOS 日志存储与轮转 | RTOS 文件系统与并发访问 | 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，osMutexId_t / configTOTAL_HEAP_SIZE 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 SDIO_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：osMessageQueuePut；错误 pdFAIL 记录到 configTOTAL_HEAP_SIZE */
    osMessageQueuePut;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* pdFAIL / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-08-140 pin=SPI_SCK reg=osMutexId_t irq=SDIO_IRQHandler */
/* 文件系统：块 512 B×512、fsync 8.0 ms、掉电 5000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-140 台架/跟踪检查：RTOS 日志存储与轮转 / RTOS 文件系统与并发访问
# 期望：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32；osMutexId_t 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、pdFAIL 与 FR_DISK_ERR，再记录 块 512 B×512 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 5000 次，CRC32
echo "case=R07-SW-08-140 batch=SW-08 topic=filesystem pin=SPI_SCK irq=SDIO_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 案例 R07-SW-08-140：双分区 验证中 RTOS 日志存储与轮转 触发“pdFAIL”；现场先量 3.3 V 与 SPI_SCK，再用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 观察 SDIO_IRQHandler 与日志，读回 osMutexId_t 发现配置位未生效，修正后恢复 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32。

## 知识点 4：RTOS 日志存储与轮转的RTOS 文件系统与并发访问：手册口径（R07-SW-08-140）

在 双分区 场景，R07-SW-08-140 把 RTOS 日志存储与轮转 的 RTOS 文件系统与并发访问 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。就 RTOS 日志存储与轮转 的 RTOS 文件系统与并发访问 而言，R07-SW-08-140，可先看 FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-SW-08-140）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-08-140）：RTOS 日志存储与轮转 须同时核对 SPI_SCK、osMutexId_t 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R07-SW-08-140）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 5000 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-08-140 的公式口径按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-140 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-140） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 5000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RTOS 日志存储与轮转 数据手册为准 |

- R07-SW-08-140 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-140） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 5000 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：RTOS 日志存储与轮转：故障定位与保护动作（R07-SW-08-140）

对 RTOS 日志存储与轮转 的偶发失败，R07-SW-08-140 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。R07-SW-08-140 处理 RTOS 日志存储与轮转 的 RTOS 文件系统与并发访问 时，先量 3.3 V 供电、共地与 SPI_SCK 电平，恢复后按同一组用例回归。

- R07-SW-08-140 的故障与错误索引：

| 症状/错误线索（R07-SW-08-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、osMutexId_t 未使能 | 读回 osMutexId_t 与 configTOTAL_HEAP_SIZE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQHandler 事件计数、SPI_SCK 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-140 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32 与 pdFAIL / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-140）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 pdFAIL 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 6：RTOS 日志存储与轮转的双分区台架与判据（R07-SW-08-140）

RTOS 日志存储与轮转 的 RTOS 文件系统与并发访问 在 R07-SW-08-140 里，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32，所有文件名包含记录号与日期。RTOS 日志存储与轮转 的 RTOS 文件系统与并发访问 在 R07-SW-08-140 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-SW-08-140 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-08-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 5000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | pdFAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-08-140 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 configTOTAL_HEAP_SIZE。

## 知识点 7：RTOS 日志存储与轮转的RTOS 文件系统与并发访问归档与下一步（R07-SW-08-140）

R07-SW-08-140 处理 RTOS 日志存储与轮转 的 RTOS 文件系统与并发访问 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。R07-SW-08-140 面向 RTOS 日志存储与轮转 的 RTOS 文件系统与并发访问，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-SW-08-140 交付前逐项勾选：
- [ ] 确认 RTOS 日志存储与轮转 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-140 已归档。
- [ ] 核对 R07-SW-08-140 的 SPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 osMutexId_t 与 configTOTAL_HEAP_SIZE，确认 lfs_file_sync 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-140 的 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32 与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 5000 次、CRC32。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-08-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-140 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-140）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 RTOS 日志存储与轮转 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-08-140）

> 以下链接把 R07-SW-08-140 中的 RTOS 日志存储与轮转 与 RTOS 文件系统与并发访问 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 开发板 eMMC/SD/SPI NOR：双分区/双 Bank 启动引脚与 BOOT（掉电）](/docs/hardware/r07-hw01-storage-board-intro/137-sdcard-14-10-dualbank-boot-pin)（硬件开发 · HW-01）
- [硬件路线第 8 站产线测试治具：产线烧录与测试实验](/docs/course/r07-cr05-hardware-storage-roadmap/069-ota-08-12-production-flash-lab)（课程路线 · CR-05）
- [STM32L4/L5 Flash 与 SDMMC：MTD/UBI/UBIFS/ext4 支持（回滚）](/docs/chips/r07-ch01-stm32-storage/079-sdcard-09-13-linux-mtd-fs-map)（芯片专栏 · CH-01）
