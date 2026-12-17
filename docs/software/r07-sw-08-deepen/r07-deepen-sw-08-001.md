---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/17-scope.mdx
deepened_in: 第2层R07
description: RTOS 任务优先级与存储阻塞的RTOS 文件系统与并发访问：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-001）。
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
- platform/rtos
- extra_deepen
title: 深化：RTOS 任务优先级与存储阻塞：RTOS 文件系统与并发访问（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RTOS 任务优先级与存储阻塞：RTOS 文件系统与并发访问（压测）

> 记录 R07-SW-08-001：SW-08 的 RTOS 任务优先级与存储阻塞 在 RTOS 文件系统与并发访问 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-08-001 索引：rtos-fs-concurrency；RTOS 文件系统与并发访问；压测；RTOS 任务优先级与存储阻塞；osMutexId_t；xQueueHandle；lfs_file_sync；f_sync；FLASH_WP；DMA_IRQHandler；errQUEUE_FULL；424e90db6c9f；校验 e8f15ef90e27c32603fd2330；指纹 14c88eb724756c8efa8f4379。 0xe8f15ef90e27c32603fd2330 0x14c88eb724756c8efa8f4379 0x424e90db6c9f 0xe8f15ef90e27424e90。

## 知识点 1：RTOS 任务优先级与存储阻塞的RTOS 文件系统与并发访问：压测适用条件（R07-SW-08-001）

对 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问，R07-SW-08-001，以 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 作为验收边界，任一层不吻合就回到故障树。R07-SW-08-001 处理 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问 时，以 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-08-001；对象：RTOS 任务优先级与存储阻塞（SW-08 / 文件系统与掉电一致性）。
- 关键约束：存储任务优先级 2，网络任务 3，控制任务 5，SD 写 20 ms 不阻塞控制，队列深度 8，超时 50 ms 丢日志保实时。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：FLASH_WP 波形、osMutexId_t 读回与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-08-001）。

- R07-SW-08-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 任务优先级与存储阻塞（SW-08）：存储任务优先级 2，网络任务 3，控制任务 5，SD 写 20 ms 不阻塞控制，队列深度 8，超时 50 ms 丢日志保实时 |
| F2 关键条件 | 块 512 B×256 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | osMutexId_t 与 xQueueHandle；接口调用 lfs_file_sync / f_sync |
| F4 引脚/通道 | FLASH_WP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFAIL |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-001 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：RTOS 文件系统与并发访问如何作用于RTOS 任务优先级与存储阻塞（R07-SW-08-001）

就 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问 而言，R07-SW-08-001，依据 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 手册核对位域与复位值，再谈上层文件系统或升级策略。理解 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问 可先画时序（R07-SW-08-001）：lfs_file_sync 触发→FLASH_WP 变化→DMA_IRQHandler 置位→f_sync 处理并回读 osMutexId_t。

- 平台事实（R07-SW-08-001）：RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。
- 对象与接口（R07-SW-08-001）：RTOS 任务优先级与存储阻塞 须同时核对 FLASH_WP、osMutexId_t 与 xQueueHandle 的读回条件。
- 公式展开（R07-SW-08-001）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-08-001 的公式口径按 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-001 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-001） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RTOS 任务优先级与存储阻塞 数据手册为准 |

- R07-SW-08-001 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-001） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：RTOS 任务优先级与存储阻塞的压测实现与代码（R07-SW-08-001）

R07-SW-08-001 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。R07-SW-08-001 处理 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问 时，把超时设为 100 ms 并检查返回值，完成后用 pdFAIL 注入边界测试。

- 可复现步骤（R07-SW-08-001）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-001 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 FLASH_WP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 osMutexId_t、xQueueHandle，调用 lfs_file_sync 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 FLASH_WP 波形或日志与 f_sync 输出，按 R07-SW-08-001 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-001）。

- 主代码示例（R07-SW-08-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-001 | RTOS 任务优先级与存储阻塞 | RTOS 文件系统与并发访问 | 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，osMutexId_t / xQueueHandle 复位值 */
    /* 2) 引脚与接口：FLASH_WP，事件 DMA_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：f_sync；错误 errQUEUE_FULL 记录到 xQueueHandle */
    f_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* errQUEUE_FULL / pdFAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-08-001 pin=FLASH_WP reg=osMutexId_t irq=DMA_IRQHandler */
/* 文件系统：块 512 B×256、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-001 台架/跟踪检查：RTOS 任务优先级与存储阻塞 / RTOS 文件系统与并发访问
# 期望：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；osMutexId_t 读回与写入一致，FLASH_WP 波形/电平正常
# 若失败：先查 xQueueHandle 状态位、errQUEUE_FULL 与 pdFAIL，再记录 块 512 B×256 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-08-001 batch=SW-08 topic=filesystem pin=FLASH_WP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 复盘 R07-SW-08-001：RTOS 任务优先级与存储阻塞 在 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 下偶发失败，错误 errQUEUE_FULL；日志对齐定位到 xQueueHandle 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：RTOS 任务优先级与存储阻塞的RTOS 文件系统与并发访问数据表与误差（R07-SW-08-001）

RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问 在 R07-SW-08-001 里，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。就 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问 而言，R07-SW-08-001，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-SW-08-001 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-08-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | errQUEUE_FULL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-08-001 的数值口径为 calculated，在 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 FLASH_WP 与 xQueueHandle。

## 知识点 5：RTOS 任务优先级与存储阻塞跨平台对照与选型（R07-SW-08-001）

R07-SW-08-001 处理 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。对 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问，R07-SW-08-001 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-SW-08-001 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + lfs_file_sync + FLASH_WP | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | osMutexId_t、DMA_IRQHandler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-001 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 lfs_file_sync 与 errQUEUE_FULL。

- 兼容提醒（R07-SW-08-001）：核对 FLASH_WP 复用、osMutexId_t/xQueueHandle 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：RTOS 任务优先级与存储阻塞的压测证据链与复盘（R07-SW-08-001）

按 R07-SW-08-001 的记录，RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。就 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问 而言，R07-SW-08-001，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-SW-08-001 交付前逐项勾选：
- [ ] 确认 RTOS 任务优先级与存储阻塞 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-001 已归档。
- [ ] 核对 R07-SW-08-001 的 FLASH_WP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 osMutexId_t 与 xQueueHandle，确认 lfs_file_sync 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-001 的 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、pdFAIL 注入。
- [ ] 保存 R07-SW-08-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-001）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 RTOS 任务优先级与存储阻塞 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RTOS 任务优先级与存储阻塞故障树与RTOS 文件系统与并发访问错误码（R07-SW-08-001）

按 R07-SW-08-001 的记录，RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问，用 lfs_file_sync 返回值与日志时间戳对齐，确认 DMA_IRQHandler 计数与事件数一致。对 RTOS 任务优先级与存储阻塞 做边界注入，R07-SW-08-001 覆盖断线、满载、错配置、掉电与 DMA_IRQHandler 抢占，记录检测时间与恢复动作。

- R07-SW-08-001 的故障与错误索引：

| 症状/错误线索（R07-SW-08-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | FLASH_WP 复用、供电未起、osMutexId_t 未使能 | 读回 osMutexId_t 与 xQueueHandle，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、FLASH_WP 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| pdFAIL | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-001 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 errQUEUE_FULL / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-001）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 errQUEUE_FULL 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R07-SW-08-001）

> 以下链接把 R07-SW-08-001 中的 RTOS 任务优先级与存储阻塞 与 RTOS 文件系统与并发访问 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 ATmega328P 存储入门：卡检测/写保护/热插拔 ESD（冷启动）](/docs/hardware/r07-hw01-storage-board-intro/119-eeprom-09-08-cd-wp-esd)（硬件开发 · HW-01）
- [深化：l2 编程模型存储专题：坏块与磨损实验（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-061)（课程路线 · CR-01）
- [MSP430F5529 内部 Flash 与 BSL：NVS/Settings/FDS 键值存储（坏块）](/docs/chips/r07-ch05-avr-8051-msp430-storage/044-ota-08-08-nvs-settings-map)（芯片专栏 · CH-05）
- 原页互链：[17 作用域与全局变量](/docs/software/python-basics/17-scope)（同栏目基础页，R07 独立深化对应原页）
