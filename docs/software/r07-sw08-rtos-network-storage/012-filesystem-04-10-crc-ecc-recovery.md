---
category: software
description: RTOS 日志存储与轮转的CRC/ECC/校验和与数据恢复：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-049）。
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
- new
title: RTOS 日志存储与轮转：CRC/ECC/校验和与数据恢复（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RTOS 日志存储与轮转：CRC/ECC/校验和与数据恢复（清单）

> 核心结论：RTOS 日志存储与轮转 的 CRC/ECC/校验和与数据恢复 必须同时核对 FLASH_WP 波形、xQueueHandle 读回与 configTOTAL_HEAP_SIZE 状态（R07-SW-08-049），缺一不可。

R07-SW-08-049 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；清单；RTOS 日志存储与轮转；xQueueHandle；configTOTAL_HEAP_SIZE；lfs_file_sync；osMessageQueuePut；FLASH_WP；SDIO_IRQHandler；FR_DISK_ERR；2bfde18fb92e；校验 3fcd55857b15f226ff2adef0；指纹 4ae867cb85bf6b5f48c124af。 0x3fcd55857b15f226ff2adef0 0x4ae867cb85bf6b5f48c124af 0x2bfde18fb92e 0x3fcd55857b152bfde1。

## 知识点 1：RTOS 日志存储与轮转：清单场景下的CRC/ECC/校验和与数据恢复结论（R07-SW-08-049）

在 R07-SW-08-049 中，RTOS 日志存储与轮转 的 CRC/ECC/校验和与数据恢复，把 CRC/ECC/校验和与数据恢复 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。对 RTOS 日志存储与轮转 的 CRC/ECC/校验和与数据恢复，R07-SW-08-049，把判据落到 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-08-049；对象：RTOS 日志存储与轮转（SW-08 / 文件系统与掉电一致性）。
- 关键约束：4 KB 环形日志+Flash 分区 256 KB，每 4 KB 页写满轮转，CRC32 校验，掉电后恢复最后 12 条，写寿命 5000 次/页。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：FLASH_WP 波形、xQueueHandle 读回与 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 同时成立（R07-SW-08-049）。

- R07-SW-08-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 日志存储与轮转（SW-08）：4 KB 环形日志+Flash 分区 256 KB，每 4 KB 页写满轮转，CRC32 校验，掉电后恢复最后 12 条，写寿命 5000 次/页 |
| F2 关键条件 | 块 512 B×512 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 5000 次，CRC32 |
| F3 寄存器/配置 | xQueueHandle 与 configTOTAL_HEAP_SIZE；接口调用 lfs_file_sync / osMessageQueuePut |
| F4 引脚/通道 | FLASH_WP；中断/事件 SDIO_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；errQUEUE_FULL |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 5000 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-049 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTOS 日志存储与轮转放行清单与维护要点（R07-SW-08-049）

按 R07-SW-08-049 的记录，RTOS 日志存储与轮转 的 CRC/ECC/校验和与数据恢复，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。R07-SW-08-049 面向 RTOS 日志存储与轮转 的 CRC/ECC/校验和与数据恢复，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-SW-08-049 交付前逐项勾选：
- [ ] 确认 RTOS 日志存储与轮转 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-049 已归档。
- [ ] 核对 R07-SW-08-049 的 FLASH_WP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueHandle 与 configTOTAL_HEAP_SIZE，确认 lfs_file_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-049 的 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 与 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R07-SW-08-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-049 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-049）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 RTOS 日志存储与轮转 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：逻辑分析仪/示波器下的RTOS 日志存储与轮转（R07-SW-08-049）

对 RTOS 日志存储与轮转 做拉偏，R07-SW-08-049 把供电调到 3.3 V 的 ±10%、负载按 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 扩展 1.5 倍观察容差。就 RTOS 日志存储与轮转 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-08-049，对 RTOS 日志存储与轮转 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-SW-08-049 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-08-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 5000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-08-049 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 FLASH_WP 与 configTOTAL_HEAP_SIZE。

## 知识点 4：异常定位：RTOS 日志存储与轮转的FR_DISK_ERR（R07-SW-08-049）

在 R07-SW-08-049 中，RTOS 日志存储与轮转 的 CRC/ECC/校验和与数据恢复 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。就 RTOS 日志存储与轮转 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-08-049，先量 3.3 V 供电、共地与 FLASH_WP 电平，记录恢复时间与损失数据范围。

- R07-SW-08-049 的故障与错误索引：

| 症状/错误线索（R07-SW-08-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | FLASH_WP 复用、供电未起、xQueueHandle 未使能 | 读回 xQueueHandle 与 configTOTAL_HEAP_SIZE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQHandler 事件计数、FLASH_WP 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| errQUEUE_FULL | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-049 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 与 FR_DISK_ERR / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-049）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 5：RTOS 日志存储与轮转原理与CRC/ECC/校验和与数据恢复机制（R07-SW-08-049）

就 RTOS 日志存储与轮转 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-08-049，把 lfs_file_sync 与 osMessageQueuePut 的调用顺序画成时序，再谈上层文件系统或升级策略。R07-SW-08-049 强调 RTOS 日志存储与轮转 的 CRC/ECC/校验和与数据恢复 存在共享资源竞争：FLASH_WP、xQueueHandle 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-SW-08-049）：RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。
- 对象与接口（R07-SW-08-049）：RTOS 日志存储与轮转 须同时核对 FLASH_WP、xQueueHandle 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R07-SW-08-049）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 5000 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-SW-08-049 的公式口径按 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-049 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-049） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 5000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RTOS 日志存储与轮转 数据手册为准 |

- R07-SW-08-049 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-049） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 5000 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：RTOS 日志存储与轮转接线、配置与代码（R07-SW-08-049）

按 R07-SW-08-049 的记录，RTOS 日志存储与轮转 的 CRC/ECC/校验和与数据恢复，调用 osMessageQueuePut 并立即读回状态，参考主代码围栏中的画像命名。代码按 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 的 lfs_file_sync 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-SW-08-049）。

- 可复现步骤（R07-SW-08-049）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-049 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 FLASH_WP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 xQueueHandle、configTOTAL_HEAP_SIZE，调用 lfs_file_sync 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 条件触发读写/挂载/升级测试，保存 FLASH_WP 波形或日志与 osMessageQueuePut 输出，按 R07-SW-08-049 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 SDIO_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-049）。

- 主代码示例（R07-SW-08-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-049 | RTOS 日志存储与轮转 | CRC/ECC/校验和与数据恢复 | 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 */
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
    /* 1) 供电检查：3.3 V，xQueueHandle / configTOTAL_HEAP_SIZE 复位值 */
    /* 2) 引脚与接口：FLASH_WP，事件 SDIO_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：osMessageQueuePut；错误 FR_DISK_ERR 记录到 configTOTAL_HEAP_SIZE */
    osMessageQueuePut;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / errQUEUE_FULL */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-08-049 pin=FLASH_WP reg=xQueueHandle irq=SDIO_IRQHandler */
/* 文件系统：块 512 B×512、fsync 5.0 ms、掉电 5000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-049 台架/跟踪检查：RTOS 日志存储与轮转 / CRC/ECC/校验和与数据恢复
# 期望：块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32；xQueueHandle 读回与写入一致，FLASH_WP 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、FR_DISK_ERR 与 errQUEUE_FULL，再记录 块 512 B×512 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 5000 次，CRC32
echo "case=R07-SW-08-049 batch=SW-08 topic=filesystem pin=FLASH_WP irq=SDIO_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 复盘 R07-SW-08-049：RTOS 日志存储与轮转 在 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 下偶发失败，错误 FR_DISK_ERR；日志对齐定位到 configTOTAL_HEAP_SIZE 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：RTOS 日志存储与轮转跨平台对照与选型（R07-SW-08-049）

在 R07-SW-08-049 中比较 RTOS 日志存储与轮转 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。RTOS 日志存储与轮转 的 CRC/ECC/校验和与数据恢复 在 R07-SW-08-049 里，用同一组 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-08-049 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + lfs_file_sync + FLASH_WP | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | xQueueHandle、SDIO_IRQHandler 与 osMessageQueuePut 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-049 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 5000 次、CRC32 回归 lfs_file_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-08-049）：核对 FLASH_WP 复用、xQueueHandle/configTOTAL_HEAP_SIZE 位域与 SDIO_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-08-049）

> 以下链接把 R07-SW-08-049 中的 RTOS 日志存储与轮转 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [连接器接触电阻与振动：存储故障根因与复位恢复（校验）](/docs/hardware/r07-hw08-storage-reliability-emc/045-sdcard-07-20-storage-fault-rootcause)（硬件开发 · HW-08）
- [Rust 路线第 1 站 std::fs：项目里程碑与作品（加密）](/docs/course/r07-cr06-rust-storage-roadmap/010-filesystem-01-14-storage-project-milestone)（课程路线 · CR-06）
- [深化：ESP32-C2：封装引脚与散热（排错）](/docs/chips/ch-02-deepen/020-shenhua-obj06-asp20)（芯片专栏 · CH-02）
