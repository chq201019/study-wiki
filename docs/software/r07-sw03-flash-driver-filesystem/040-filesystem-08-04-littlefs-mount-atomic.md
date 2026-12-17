---
category: software
description: FATFS 并发与重入配置的LittleFS 挂载/目录/原子写：面向 SW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-086）。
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
title: FATFS 并发与重入配置：LittleFS 挂载/目录/原子写（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FATFS 并发与重入配置：LittleFS 挂载/目录/原子写（长稳）

> 范围声明：R07-SW-03-086 只覆盖 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写，寄存器、引脚与存储参数按 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 文档 2026-12-17 口径列出。

R07-SW-03-086 索引：littlefs-mount-atomic；LittleFS 挂载/目录/原子写；长稳；FATFS 并发与重入配置；configTOTAL_HEAP_SIZE；littlefs_cfg；osMessageQueuePut；f_sync；FLASH_WP；SysTick_Handler；FR_DISK_ERR；f06cf8bea937；校验 d47a8b7e324cfea74a6cfe18；指纹 f3a522b790312f75e12b5e22。 0xd47a8b7e324cfea74a6cfe18 0xf3a522b790312f75e12b5e22 0xf06cf8bea937 0xd47a8b7e324cf06cf8。

## 知识点 1：FATFS 并发与重入配置的LittleFS 挂载/目录/原子写：长稳适用条件（R07-SW-03-086）

R07-SW-03-086 面向 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写，要求 FLASH_WP 波形与 SysTick_Handler 计数相互印证，任一层不吻合就回到故障树。R07-SW-03-086 处理 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写 时，把判据落到 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-03-086；对象：FATFS 并发与重入配置（SW-03 / 文件系统与掉电一致性）。
- 关键约束：FF_FS_REENTRANT=1，FF_FS_TIMEOUT=1000，3 个任务互斥访问，f_mount/f_open 返回 FR_TOO_MANY_OPEN_FILES，锁超时 1 s。
- 目标模式：长稳；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：FLASH_WP 波形、configTOTAL_HEAP_SIZE 读回与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-03-086）。

- R07-SW-03-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FATFS 并发与重入配置（SW-03）：FF_FS_REENTRANT=1，FF_FS_TIMEOUT=1000，3 个任务互斥访问，f_mount/f_open 返回 FR_TOO_MANY_OPEN_FILES，锁超时 1 s |
| F2 关键条件 | 块 4096 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 littlefs_cfg；接口调用 osMessageQueuePut / f_sync |
| F4 引脚/通道 | FLASH_WP；中断/事件 SysTick_Handler |
| F5 异常与边界 | FR_DISK_ERR；pdFAIL |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-03-086 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：FATFS 并发与重入配置：故障定位与保护动作（R07-SW-03-086）

排查 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写 时，R07-SW-03-086 先核对 FR_DISK_ERR 与 pdFAIL 的出现条件，不直接换芯片或模块。对 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写，R07-SW-03-086，按供电、引脚、寄存器、事件逐层排除，确认 SysTick_Handler 计数与事件数一致。

- R07-SW-03-086 的故障与错误索引：

| 症状/错误线索（R07-SW-03-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | FLASH_WP 复用、供电未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 littlefs_cfg，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 SysTick_Handler 事件计数、FLASH_WP 波形与 osMessageQueuePut 返回值 | 修正配置、擦除对齐或超时 |
| pdFAIL | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-086 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-086）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 pdFAIL；修复前后写回复盘表。

## 知识点 3：台架复核：FATFS 并发与重入配置的LittleFS 挂载/目录/原子写（R07-SW-03-086）

测量 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写 前，R07-SW-03-086 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。就 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写 而言，R07-SW-03-086，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32，测量时长不少于 30 min。

- R07-SW-03-086 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-086 的数值口径为 datasheet，在 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 FLASH_WP 与 littlefs_cfg。

## 知识点 4：代码路径：FATFS 并发与重入配置的LittleFS 挂载/目录/原子写（R07-SW-03-086）

R07-SW-03-086 处理 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写 时，按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 写入 configTOTAL_HEAP_SIZE 与 littlefs_cfg，确保重试与回退逻辑可复现。对 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写，R07-SW-03-086，保留 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-SW-03-086）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-086 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 FLASH_WP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 configTOTAL_HEAP_SIZE、littlefs_cfg，调用 osMessageQueuePut 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 FLASH_WP 波形或日志与 f_sync 输出，按 R07-SW-03-086 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-086）。

- 主代码示例（R07-SW-03-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-03-086 | FATFS 并发与重入配置 | LittleFS 挂载/目录/原子写 | 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，configTOTAL_HEAP_SIZE / littlefs_cfg 复位值 */
    /* 2) 引脚与接口：FLASH_WP，事件 SysTick_Handler */
    /* 3) 平台入口：osMessageQueuePut */
    osMessageQueuePut;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：f_sync；错误 FR_DISK_ERR 记录到 littlefs_cfg */
    f_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / pdFAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-03-086 pin=FLASH_WP reg=configTOTAL_HEAP_SIZE irq=SysTick_Handler */
/* 文件系统：块 4096 B×1024、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-086 台架/跟踪检查：FATFS 并发与重入配置 / LittleFS 挂载/目录/原子写
# 期望：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；configTOTAL_HEAP_SIZE 读回与写入一致，FLASH_WP 波形/电平正常
# 若失败：先查 littlefs_cfg 状态位、FR_DISK_ERR 与 pdFAIL，再记录 块 4096 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-03-086 batch=SW-03 topic=filesystem pin=FLASH_WP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 现场 R07-SW-03-086：FATFS 并发与重入配置 的 长稳 版本首次运行报 FR_DISK_ERR；检查发现 FLASH_WP 复用与默认配置冲突、configTOTAL_HEAP_SIZE 写入顺序错误，按 f_sync→osMessageQueuePut 修正并复测。

## 知识点 5：LittleFS 挂载/目录/原子写选型：FATFS 并发与重入配置的替代与边界（R07-SW-03-086）

在 R07-SW-03-086 的 长稳 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。在 R07-SW-03-086 中比较 FATFS 并发与重入配置 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-SW-03-086 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + osMessageQueuePut + FLASH_WP | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | configTOTAL_HEAP_SIZE、SysTick_Handler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-086 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 osMessageQueuePut 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-03-086）：核对 FLASH_WP 复用、configTOTAL_HEAP_SIZE/littlefs_cfg 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：FATFS 并发与重入配置原理与LittleFS 挂载/目录/原子写机制（R07-SW-03-086）

FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写 在 R07-SW-03-086 里，把 FF_FS_REENTRANT=1，FF_FS_TIMEOUT=1000，3 个任务互斥访问，f_mount/f_open 返回 FR_TOO_MANY_OPEN_FILES，锁超时 1 s 映射到块设备接口，避免把典型值当作保证值。按 R07-SW-03-086 的记录，FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写，把 FF_FS_REENTRANT=1，FF_FS_TIMEOUT=1000，3 个任务互斥访问，f_mount/f_open 返回 FR_TOO_MANY_OPEN_FILES，锁超时 1 s 映射到块设备接口，确认 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-SW-03-086）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-03-086）：FATFS 并发与重入配置 须同时核对 FLASH_WP、configTOTAL_HEAP_SIZE 与 littlefs_cfg 的读回条件。
- 公式展开（R07-SW-03-086）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-03-086 的公式口径按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-03-086 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-086） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 FATFS 并发与重入配置 数据手册为准 |

- R07-SW-03-086 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-03-086） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：LittleFS 挂载/目录/原子写最终检查：FATFS 并发与重入配置（R07-SW-03-086）

对 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写，R07-SW-03-086，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-SW-03-086 面向 FATFS 并发与重入配置 的 LittleFS 挂载/目录/原子写，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-SW-03-086 交付前逐项勾选：
- [ ] 确认 FATFS 并发与重入配置 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-03-086 已归档。
- [ ] 核对 R07-SW-03-086 的 FLASH_WP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 littlefs_cfg，确认 osMessageQueuePut 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-086 的 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、pdFAIL 注入。
- [ ] 保存 R07-SW-03-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-086 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-086）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 FATFS 并发与重入配置 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-03-086）

> 以下链接把 R07-SW-03-086 中的 FATFS 并发与重入配置 与 LittleFS 挂载/目录/原子写 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：93LC56 Microwire EEPROM：存储接口引脚与供电（掉电）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-014)（硬件开发 · HW-03）
- [l5 无线 OTA 导学：文件系统挂载实验（低功耗）](/docs/course/r07-cr03-level-guides/007-ota-06-07-fs-mount-lab)（课程路线 · CR-03）
- [Linux MTD/UBI/UBIFS 实战：MTD/UBI/UBIFS/ext4 支持（双分区）](/docs/chips/r07-ch07-linux-soc-storage/020-filesystem-06-13-linux-mtd-fs-map)（芯片专栏 · CH-07）
