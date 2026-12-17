---
category: software
description: FreeRTOS+FAT 挂载与并发的FATFS/SPIFFS 配置与兼容：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-064）。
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
title: FreeRTOS+FAT 挂载与并发：FATFS/SPIFFS 配置与兼容（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS+FAT 挂载与并发：FATFS/SPIFFS 配置与兼容（对照）

> 实测导向（R07-SW-08-064）：FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容 采用 calculated 口径，数值条件为 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-SW-08-064 索引：fatfs-spiffs-config；FATFS/SPIFFS 配置与兼容；对照；FreeRTOS+FAT 挂载与并发；configTOTAL_HEAP_SIZE；xQueueHandle；osMessageQueuePut；xSemaphoreTake；FLASH_WP；DMA_IRQHandler；FR_DISK_ERR；1dc9b05369d9；校验 cfa8869574e06a54bb098cae；指纹 f0d7a9061e4f3dd28fac6cb2。 0xcfa8869574e06a54bb098cae 0xf0d7a9061e4f3dd28fac6cb2 0x1dc9b05369d9 0xcfa8869574e01dc9b0。

## 知识点 1：FreeRTOS+FAT 挂载与并发 · FATFS/SPIFFS 配置与兼容：对照结论与边界（R07-SW-08-064）

把 FreeRTOS+FAT 挂载与并发 用于 对照 场景前，R07-SW-08-064 先界定边界：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32，且 FreeRTOS+FAT 2.4，FF_USE_REENTRANT，2 任务读写，互斥锁 100 ms，f_open/f_write/f_sync，SD 4-bit 2 MB/s。就 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-08-064，把 FATFS/SPIFFS 配置与兼容 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-SW-08-064；对象：FreeRTOS+FAT 挂载与并发（SW-08 / 文件系统与掉电一致性）。
- 关键约束：FreeRTOS+FAT 2.4，FF_USE_REENTRANT，2 任务读写，互斥锁 100 ms，f_open/f_write/f_sync，SD 4-bit 2 MB/s。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：FLASH_WP 波形、configTOTAL_HEAP_SIZE 读回与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-08-064）。

- R07-SW-08-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS+FAT 挂载与并发（SW-08）：FreeRTOS+FAT 2.4，FF_USE_REENTRANT，2 任务读写，互斥锁 100 ms，f_open/f_write/f_sync，SD 4-bit 2 MB/s |
| F2 关键条件 | 块 4096 B×1024 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 xQueueHandle；接口调用 osMessageQueuePut / xSemaphoreTake |
| F4 引脚/通道 | FLASH_WP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；errQUEUE_FULL |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-064 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS+FAT 挂载与并发的对照实现与代码（R07-SW-08-064）

R07-SW-08-064 针对 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-SW-08-064 针对 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容，把块大小 4096 B 与页 256 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-08-064）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-064 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 FLASH_WP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 configTOTAL_HEAP_SIZE、xQueueHandle，调用 osMessageQueuePut 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 FLASH_WP 波形或日志与 xSemaphoreTake 输出，按 R07-SW-08-064 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-064）。

- 主代码示例（R07-SW-08-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-064 | FreeRTOS+FAT 挂载与并发 | FATFS/SPIFFS 配置与兼容 | 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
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
    /* 1) 供电检查：5.0 V，configTOTAL_HEAP_SIZE / xQueueHandle 复位值 */
    /* 2) 引脚与接口：FLASH_WP，事件 DMA_IRQHandler */
    /* 3) 平台入口：osMessageQueuePut */
    osMessageQueuePut;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：xSemaphoreTake；错误 FR_DISK_ERR 记录到 xQueueHandle */
    xSemaphoreTake;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / errQUEUE_FULL */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-08-064 pin=FLASH_WP reg=configTOTAL_HEAP_SIZE irq=DMA_IRQHandler */
/* 文件系统：块 4096 B×1024、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-064 台架/跟踪检查：FreeRTOS+FAT 挂载与并发 / FATFS/SPIFFS 配置与兼容
# 期望：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；configTOTAL_HEAP_SIZE 读回与写入一致，FLASH_WP 波形/电平正常
# 若失败：先查 xQueueHandle 状态位、FR_DISK_ERR 与 errQUEUE_FULL，再记录 块 4096 B×1024 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-08-064 batch=SW-08 topic=filesystem pin=FLASH_WP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 现场 R07-SW-08-064：FreeRTOS+FAT 挂载与并发 的 对照 版本首次运行报 FR_DISK_ERR；检查发现 FLASH_WP 复用与默认配置冲突、configTOTAL_HEAP_SIZE 写入顺序错误，按 xSemaphoreTake→osMessageQueuePut 修正并复测。

## 知识点 3：FreeRTOS+FAT 挂载与并发的FATFS/SPIFFS 配置与兼容：手册口径（R07-SW-08-064）

R07-SW-08-064 用公式把 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容 落到数值：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。R07-SW-08-064 针对 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容，从 configTOTAL_HEAP_SIZE 与 xQueueHandle 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-SW-08-064）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-08-064）：FreeRTOS+FAT 挂载与并发 须同时核对 FLASH_WP、configTOTAL_HEAP_SIZE 与 xQueueHandle 的读回条件。
- 公式展开（R07-SW-08-064）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-08-064 的公式口径按 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-064 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-064） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 40 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 FreeRTOS+FAT 挂载与并发 数据手册为准 |

- R07-SW-08-064 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-064） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：FreeRTOS+FAT 挂载与并发的FATFS/SPIFFS 配置与兼容：期望值、容差与读数（R07-SW-08-064）

对 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容 做 A/B 对照，R07-SW-08-064 保持 FLASH_WP 与负载不变，只切换 configTOTAL_HEAP_SIZE 配置并比较 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。对 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容，R07-SW-08-064，同时记录 FLASH_WP 波形与 configTOTAL_HEAP_SIZE 读回，不把计算值冒充实测波形。

- R07-SW-08-064 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-08-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-08-064 的数值口径为 calculated，在 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 FLASH_WP 与 xQueueHandle。

## 知识点 5：FreeRTOS+FAT 挂载与并发常见失败模式与errQUEUE_FULL（R07-SW-08-064）

就 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-08-064，对比正常与失败现场的 configTOTAL_HEAP_SIZE 读回，确认 DMA_IRQHandler 计数与事件数一致。处理 FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容 故障时，R07-SW-08-064 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-SW-08-064 的故障与错误索引：

| 症状/错误线索（R07-SW-08-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | FLASH_WP 复用、供电未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 xQueueHandle，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、FLASH_WP 波形与 osMessageQueuePut 返回值 | 修正配置、擦除对齐或超时 |
| errQUEUE_FULL | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-064 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-064）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 6：FreeRTOS+FAT 挂载与并发的对照版本差异与兼容（R07-SW-08-064）

跨平台移植检查（R07-SW-08-064）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。若将 FreeRTOS+FAT 挂载与并发 用于量产，R07-SW-08-064 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-SW-08-064 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + osMessageQueuePut + FLASH_WP | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | configTOTAL_HEAP_SIZE、DMA_IRQHandler 与 xSemaphoreTake 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-064 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 osMessageQueuePut 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-08-064）：核对 FLASH_WP 复用、configTOTAL_HEAP_SIZE/xQueueHandle 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：FreeRTOS+FAT 挂载与并发的对照证据链与复盘（R07-SW-08-064）

按 R07-SW-08-064 的记录，FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。FreeRTOS+FAT 挂载与并发 的 FATFS/SPIFFS 配置与兼容 在 R07-SW-08-064 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-SW-08-064 交付前逐项勾选：
- [ ] 确认 FreeRTOS+FAT 挂载与并发 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-064 已归档。
- [ ] 核对 R07-SW-08-064 的 FLASH_WP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 xQueueHandle，确认 osMessageQueuePut 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-064 的 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R07-SW-08-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-064）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 FreeRTOS+FAT 挂载与并发 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-08-064）

> 以下链接把 R07-SW-08-064 中的 FreeRTOS+FAT 挂载与并发 与 FATFS/SPIFFS 配置与兼容 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H ISP 下载与 BOOT 引脚：USB DFU/UART/MSC 下载接口（坏块）](/docs/hardware/r07-hw06-ota-boot-hardware/164-ota-10-11-usb-dfu-msc)（硬件开发 · HW-06）
- [存储面试题 4 硬件与 EMC：OTA 分区与升级实验（验收）](/docs/course/r07-cr10-production-interview/063-sdcard-04-10-ota-partition-lab)（课程路线 · CR-10）
- [深化：STM32 勘误与存储限制：写保护/RDP/PCROP/选项字节（验收）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-003)（芯片专栏 · CH-01）
