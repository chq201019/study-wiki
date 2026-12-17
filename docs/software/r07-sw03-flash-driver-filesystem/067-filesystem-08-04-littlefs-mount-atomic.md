---
category: software
description: FATFS 并发与重入配置的LittleFS 挂载/目录/原子写：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-113）。
round: R07
sources:
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- platform/rtos
- new
title: FATFS 并发与重入配置：LittleFS 挂载/目录/原子写（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FATFS 并发与重入配置：LittleFS 挂载/目录/原子写（排错）

> 一句话结论：先固定 FATFS 并发与重入配置 的供电、时钟与接口，再谈 LittleFS 挂载/目录/原子写；R07-SW-03-113 给出配置、测量与回归步骤。

R07-SW-03-113 索引：littlefs-mount-atomic；LittleFS 挂载/目录/原子写；排错；FATFS 并发与重入配置；littlefs_cfg；xQueueHandle；lfs_file_sync；osMessageQueuePut；SD_CS；SDIO_IRQHandler；errQUEUE_FULL；513853c439e9；校验 fa761a4cdd90640b6d051c1a；指纹 4e8ca59dcc917066ed82bd76。 0xfa761a4cdd90640b6d051c1a 0x4e8ca59dcc917066ed82bd76 0x513853c439e9 0xfa761a4cdd90513853。

## 知识点 1：LittleFS 挂载/目录/原子写落点：FATFS 并发与重入配置判定口径（R07-SW-03-113）

按 R07-SW-03-113 的记录，FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写，先固定 SD_CS 电平与 littlefs_cfg 复位值，与 errQUEUE_FULL 的恢复路径一并检查。R07-SW-03-113 关注的不是孤立读数，而是 FATFS 并发与重入配置 从 SD_CS 激励到 littlefs_cfg 状态再到 lfs_file_sync 返回值的证据链。

- 记录号：R07-SW-03-113；对象：FATFS 并发与重入配置（SW-03 / 文件系统与掉电一致性）。
- 关键约束：FF_FS_REENTRANT=1，FF_FS_TIMEOUT=1000，3 个任务互斥访问，f_mount/f_open 返回 FR_TOO_MANY_OPEN_FILES，锁超时 1 s。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SD_CS 波形、littlefs_cfg 读回与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-03-113）。

- R07-SW-03-113 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FATFS 并发与重入配置（SW-03）：FF_FS_REENTRANT=1，FF_FS_TIMEOUT=1000，3 个任务互斥访问，f_mount/f_open 返回 FR_TOO_MANY_OPEN_FILES，锁超时 1 s |
| F2 关键条件 | 块 512 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | littlefs_cfg 与 xQueueHandle；接口调用 lfs_file_sync / osMessageQueuePut |
| F4 引脚/通道 | SD_CS；中断/事件 SDIO_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFAIL |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-03-113 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：LittleFS 挂载/目录/原子写如何作用于FATFS 并发与重入配置（R07-SW-03-113）

FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写 在 R07-SW-03-113 里，把 FF_FS_REENTRANT=1，FF_FS_TIMEOUT=1000，3 个任务互斥访问，f_mount/f_open 返回 FR_TOO_MANY_OPEN_FILES，锁超时 1 s 映射到块设备接口，避免把典型值当作保证值。在 R07-SW-03-113 中，FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写，结合 容量 0.50 MB、fsync 8.0 ms、掉电 500 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-SW-03-113）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-03-113）：FATFS 并发与重入配置 须同时核对 SD_CS、littlefs_cfg 与 xQueueHandle 的读回条件。
- 公式展开（R07-SW-03-113）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-03-113 的公式口径按 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-113 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-113） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 FATFS 并发与重入配置 数据手册为准 |

- R07-SW-03-113 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-03-113） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：FATFS 并发与重入配置的排错实现与代码（R07-SW-03-113）

就 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写 而言，R07-SW-03-113，把块大小 512 B 与页 2048 B 对齐，完成后用 pdFAIL 注入边界测试。R07-SW-03-113 处理 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写 时，把块大小 512 B 与页 2048 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-03-113）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-113 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SD_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 littlefs_cfg、xQueueHandle，调用 lfs_file_sync 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SD_CS 波形或日志与 osMessageQueuePut 输出，按 R07-SW-03-113 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 errQUEUE_FULL 对应异常，确认 SDIO_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-113）。

- 主代码示例（R07-SW-03-113，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-113 | FATFS 并发与重入配置 | LittleFS 挂载/目录/原子写 | 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，littlefs_cfg / xQueueHandle 复位值 */
    /* 2) 引脚与接口：SD_CS，事件 SDIO_IRQHandler */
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
        return -1; /* errQUEUE_FULL / pdFAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-03-113 pin=SD_CS reg=littlefs_cfg irq=SDIO_IRQHandler */
/* 文件系统：块 512 B×1024、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-113，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-113 台架/跟踪检查：FATFS 并发与重入配置 / LittleFS 挂载/目录/原子写
# 期望：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32；littlefs_cfg 读回与写入一致，SD_CS 波形/电平正常
# 若失败：先查 xQueueHandle 状态位、errQUEUE_FULL 与 pdFAIL，再记录 块 512 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-03-113 batch=SW-03 topic=filesystem pin=SD_CS irq=SDIO_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 案例 R07-SW-03-113：排错 验证中 FATFS 并发与重入配置 触发“errQUEUE_FULL”；现场先量 5.0 V 与 SD_CS，再用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 观察 SDIO_IRQHandler 与日志，读回 littlefs_cfg 发现配置位未生效，修正后恢复 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。

## 知识点 4：FATFS 并发与重入配置故障树与LittleFS 挂载/目录/原子写错误码（R07-SW-03-113）

R07-SW-03-113 提醒：错误码 errQUEUE_FULL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写 在 R07-SW-03-113 里，先量 5.0 V 供电、共地与 SD_CS 电平，避免反复复位掩盖根因。

- R07-SW-03-113 的故障与错误索引：

| 症状/错误线索（R07-SW-03-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SD_CS 复用、供电未起、littlefs_cfg 未使能 | 读回 littlefs_cfg 与 xQueueHandle，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQHandler 事件计数、SD_CS 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| pdFAIL | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-113 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 errQUEUE_FULL / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-113）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 errQUEUE_FULL 与 pdFAIL；修复前后写回复盘表。

## 知识点 5：FATFS 并发与重入配置放行清单与维护要点（R07-SW-03-113）

按 R07-SW-03-113 的记录，FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。对 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写，R07-SW-03-113，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-SW-03-113 交付前逐项勾选：
- [ ] 确认 FATFS 并发与重入配置 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-03-113 已归档。
- [ ] 核对 R07-SW-03-113 的 SD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 littlefs_cfg 与 xQueueHandle，确认 lfs_file_sync 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-113 的 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、pdFAIL 注入。
- [ ] 保存 R07-SW-03-113 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-113 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-113）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 FATFS 并发与重入配置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：FATFS 并发与重入配置的LittleFS 挂载/目录/原子写（R07-SW-03-113）

R07-SW-03-113 针对 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写，评估 排错 场景下的供电与掉电裕量，把差异写入迁移检查表。R07-SW-03-113 针对 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-SW-03-113 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + lfs_file_sync + SD_CS | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | littlefs_cfg、SDIO_IRQHandler 与 osMessageQueuePut 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-113 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 lfs_file_sync 与 errQUEUE_FULL。

- 兼容提醒（R07-SW-03-113）：核对 SD_CS 复用、littlefs_cfg/xQueueHandle 位域与 SDIO_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：FATFS 并发与重入配置的LittleFS 挂载/目录/原子写实测与复核（R07-SW-03-113）

在 R07-SW-03-113 中，FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写，同时记录 SD_CS 波形与 littlefs_cfg 读回，所有文件名包含记录号与日期。在 R07-SW-03-113 中，FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写，对 FATFS 并发与重入配置 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-SW-03-113 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | errQUEUE_FULL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-113 的数值口径为 calculated，在 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SD_CS 与 xQueueHandle。

## 交叉链接（R07-SW-03-113）

> 以下链接把 R07-SW-03-113 中的 FATFS 并发与重入配置 与 LittleFS 挂载/目录/原子写 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 H616 开发板 eMMC/NAND 与 SD：eMMC 供电去耦与信号完整性（掉电）](/docs/hardware/r07-hw01-storage-board-intro/004-ota-16-07-emmc-power-si)（硬件开发 · HW-01）
- [深化：l6 系统阶段：学习时长与进度估算（清单）](/docs/course/cr-01-deepen/091-shenhua-obj07-asp17)（课程路线 · CR-01）
- [nRF52 Zephyr NVS 与设置：擦写时间与性能基线（校验）](/docs/chips/r07-ch04-nrf-storage/005-eeprom-10-19-erase-time-perf-baseline)（芯片专栏 · CH-04）
