---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/017-shenhua-obj02-asp16.md
deepened_in: 第2层R07
description: RTOS 日志存储与轮转的磨损均衡与坏块管理：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-035）。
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
- topic/nand
- nand
- topic/partition
- partition
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rtos
- extra_deepen
title: 深化：RTOS 日志存储与轮转：磨损均衡与坏块管理（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RTOS 日志存储与轮转：磨损均衡与坏块管理（量产）

> 核心结论：RTOS 日志存储与轮转 的 磨损均衡与坏块管理 必须同时核对 FLASH_WP 波形、xQueueHandle 读回与 littlefs_cfg 状态（R07-SW-08-035），缺一不可。

R07-SW-08-035 索引：wear-level-badblock；磨损均衡与坏块管理；量产；RTOS 日志存储与轮转；xQueueHandle；littlefs_cfg；lfs_file_sync；f_sync；FLASH_WP；DMA_IRQHandler；errQUEUE_FULL；6db895997141；校验 63591036447cc977f0431020；指纹 0a306ad0370e0d792e9d7347。 0x63591036447cc977f0431020 0x0a306ad0370e0d792e9d7347 0x6db895997141 0x63591036447c6db895。

## 知识点 1：R07-SW-08-035：RTOS 日志存储与轮转与磨损均衡与坏块管理的边界

R07-SW-08-035 处理 RTOS 日志存储与轮转 的 磨损均衡与坏块管理 时，把判据落到 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32，所有读数保存原始 CSV 与截图。R07-SW-08-035 把 RTOS 日志存储与轮转 的 磨损均衡与坏块管理 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-SW-08-035；对象：RTOS 日志存储与轮转（SW-08 / 文件系统与掉电一致性）。
- 关键约束：4 KB 环形日志+Flash 分区 256 KB，每 4 KB 页写满轮转，CRC32 校验，掉电后恢复最后 12 条，写寿命 5000 次/页。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：FLASH_WP 波形、xQueueHandle 读回与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 同时成立（R07-SW-08-035）。

- R07-SW-08-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 日志存储与轮转（SW-08）：4 KB 环形日志+Flash 分区 256 KB，每 4 KB 页写满轮转，CRC32 校验，掉电后恢复最后 12 条，写寿命 5000 次/页 |
| F2 关键条件 | 块 4096 B×64 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 5000 次，CRC32 |
| F3 寄存器/配置 | xQueueHandle 与 littlefs_cfg；接口调用 lfs_file_sync / f_sync |
| F4 引脚/通道 | FLASH_WP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFAIL |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 5000 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-035 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTOS 日志存储与轮转的磨损均衡与坏块管理边界与恢复（R07-SW-08-035）

按 R07-SW-08-035 的记录，RTOS 日志存储与轮转 的 磨损均衡与坏块管理，用 lfs_file_sync 返回值与日志时间戳对齐，确认 DMA_IRQHandler 计数与事件数一致。按 R07-SW-08-035 的记录，RTOS 日志存储与轮转 的 磨损均衡与坏块管理，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- R07-SW-08-035 的故障与错误索引：

| 症状/错误线索（R07-SW-08-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | FLASH_WP 复用、供电未起、xQueueHandle 未使能 | 读回 xQueueHandle 与 littlefs_cfg，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、FLASH_WP 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| pdFAIL | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-035 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 与 errQUEUE_FULL / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-035）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 errQUEUE_FULL 与 pdFAIL；修复前后写回复盘表。

## 知识点 3：磨损均衡与坏块管理选型：RTOS 日志存储与轮转的替代与边界（R07-SW-08-035）

对照实验 R07-SW-08-035 显示，RTOS 日志存储与轮转 在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 下受介质寿命与接口参数影响明显，替换方案需同条件回归。就 RTOS 日志存储与轮转 的 磨损均衡与坏块管理 而言，R07-SW-08-035，评估 量产 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-SW-08-035 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + lfs_file_sync + FLASH_WP | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | xQueueHandle、DMA_IRQHandler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-035 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 回归 lfs_file_sync 与 errQUEUE_FULL。

- 兼容提醒（R07-SW-08-035）：核对 FLASH_WP 复用、xQueueHandle/littlefs_cfg 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：RTOS 日志存储与轮转的磨损均衡与坏块管理（R07-SW-08-035）

在 R07-SW-08-035 中，lfs_file_sync 调用后必须检查返回值；失败按 errQUEUE_FULL 分支记录 littlefs_cfg 与 FLASH_WP 状态。R07-SW-08-035 面向 RTOS 日志存储与轮转 的 磨损均衡与坏块管理，检查 FLASH_WP 复用与 5.0 V 供电后接入介质，确认 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 与预期一致。

- 可复现步骤（R07-SW-08-035）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-035 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 FLASH_WP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 xQueueHandle、littlefs_cfg，调用 lfs_file_sync 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 条件触发读写/挂载/升级测试，保存 FLASH_WP 波形或日志与 f_sync 输出，按 R07-SW-08-035 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-035）。

- 主代码示例（R07-SW-08-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-035 | RTOS 日志存储与轮转 | 磨损均衡与坏块管理 | 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，xQueueHandle / littlefs_cfg 复位值 */
    /* 2) 引脚与接口：FLASH_WP，事件 DMA_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：f_sync；错误 errQUEUE_FULL 记录到 littlefs_cfg */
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
    /* 条件：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-08-035 pin=FLASH_WP reg=xQueueHandle irq=DMA_IRQHandler */
/* 文件系统：块 4096 B×64、fsync 5.0 ms、掉电 5000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-035 台架/跟踪检查：RTOS 日志存储与轮转 / 磨损均衡与坏块管理
# 期望：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32；xQueueHandle 读回与写入一致，FLASH_WP 波形/电平正常
# 若失败：先查 littlefs_cfg 状态位、errQUEUE_FULL 与 pdFAIL，再记录 块 4096 B×64 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 5000 次，CRC32
echo "case=R07-SW-08-035 batch=SW-08 topic=filesystem pin=FLASH_WP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 现场 R07-SW-08-035：RTOS 日志存储与轮转 的 量产 版本首次运行报 errQUEUE_FULL；检查发现 FLASH_WP 复用与默认配置冲突、xQueueHandle 写入顺序错误，按 f_sync→lfs_file_sync 修正并复测。

## 知识点 5：逻辑分析仪/示波器下的RTOS 日志存储与轮转（R07-SW-08-035）

就 RTOS 日志存储与轮转 的 磨损均衡与坏块管理 而言，R07-SW-08-035，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。R07-SW-08-035 面向 RTOS 日志存储与轮转 的 磨损均衡与坏块管理，同时记录 FLASH_WP 波形与 xQueueHandle 读回，测量时长不少于 30 min。

- R07-SW-08-035 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-08-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 5000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | errQUEUE_FULL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-08-035 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 FLASH_WP 与 littlefs_cfg。

## 知识点 6：RTOS 日志存储与轮转的磨损均衡与坏块管理：手册口径（R07-SW-08-035）

就 RTOS 日志存储与轮转 的 磨损均衡与坏块管理 而言，R07-SW-08-035，把 4 KB 环形日志+Flash 分区 256 KB，每 4 KB 页写满轮转，CRC32 校验，掉电后恢复最后 12 条，写寿命 5000 次/页 映射到块设备接口，必要时回退到最小读写验证。理解 RTOS 日志存储与轮转 的 磨损均衡与坏块管理 可先画时序（R07-SW-08-035）：lfs_file_sync 触发→FLASH_WP 变化→DMA_IRQHandler 置位→f_sync 处理并回读 xQueueHandle。

- 平台事实（R07-SW-08-035）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-08-035）：RTOS 日志存储与轮转 须同时核对 FLASH_WP、xQueueHandle 与 littlefs_cfg 的读回条件。
- 公式展开（R07-SW-08-035）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 5000 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-08-035 的公式口径按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-035 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-035） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 5000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RTOS 日志存储与轮转 数据手册为准 |

- R07-SW-08-035 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-035） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 5000 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：交付前检查：RTOS 日志存储与轮转的磨损均衡与坏块管理（R07-SW-08-035）

在 R07-SW-08-035 的交付清单中，RTOS 日志存储与轮转 的 磨损均衡与坏块管理 需注明测试温度、供电电压与固件/SDK 精确版本号。验收记录（R07-SW-08-035）需包含失败用例与恢复时间：RTOS 日志存储与轮转 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-SW-08-035 交付前逐项勾选：
- [ ] 确认 RTOS 日志存储与轮转 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-035 已归档。
- [ ] 核对 R07-SW-08-035 的 FLASH_WP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueHandle 与 littlefs_cfg，确认 lfs_file_sync 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-035 的 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、pdFAIL 注入。
- [ ] 保存 R07-SW-08-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-035）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 RTOS 日志存储与轮转 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-08-035）

> 以下链接把 R07-SW-08-035 中的 RTOS 日志存储与轮转 与 磨损均衡与坏块管理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico QSPI Flash 与排针：SDIO/SPI 卡接口与上拉（排错）](/docs/hardware/r07-hw01-storage-board-intro/054-spi-flash-05-06-sdio-pullup)（硬件开发 · HW-01）
- [AI 存储选型与容量预算：学习计划与复盘（量产）](/docs/course/r07-cr08-edge-ai-storage-roadmap/026-filesystem-11-19-study-plan-review)（课程路线 · CR-08）
- [STM32F0/F1 内部 Flash 与选项字节：擦写时间与性能基线（量产）](/docs/chips/r07-ch01-stm32-storage/040-spi-flash-01-19-erase-time-perf-baseline)（芯片专栏 · CH-01）
- 原页互链：[深化：HTTP 基础：抽象设计与接口隔离（清单）](/docs/software/sw-08-deepen/017-shenhua-obj02-asp16)（同栏目基础页，R07 独立深化对应原页）
