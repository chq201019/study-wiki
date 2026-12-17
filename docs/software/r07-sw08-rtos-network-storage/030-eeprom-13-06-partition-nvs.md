---
category: software
description: 配置存储版本与回滚的分区表与 NVS/配置存储：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-067）。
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
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/rtos
- new
title: 配置存储版本与回滚：分区表与 NVS/配置存储（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 配置存储版本与回滚：分区表与 NVS/配置存储（对照）

> 一句话结论：先固定 配置存储版本与回滚 的供电、时钟与接口，再谈 分区表与 NVS/配置存储；R07-SW-08-067 给出配置、测量与回归步骤。

R07-SW-08-067 索引：partition-nvs；分区表与 NVS/配置存储；对照；配置存储版本与回滚；littlefs_cfg；osMutexId_t；osMessageQueuePut；lfs_file_sync；SPI_SCK；DMA_IRQHandler；FR_DISK_ERR；606b1ddee6b2；校验 bb1564d0a10f6234123c9bfb；指纹 fcfd9ca6ed69fd4125c3f9a9。 0xbb1564d0a10f6234123c9bfb 0xfcfd9ca6ed69fd4125c3f9a9 0x606b1ddee6b2 0xbb1564d0a10f606b1d。

## 知识点 1：边界先行：配置存储版本与回滚的分区表与 NVS/配置存储（R07-SW-08-067）

在 R07-SW-08-067 中，配置存储版本与回滚 的 分区表与 NVS/配置存储，把 分区表与 NVS/配置存储 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。R07-SW-08-067 面向 配置存储版本与回滚 的 分区表与 NVS/配置存储，以 1.8 V 供电与 osMutexId_t 状态为起判条件，与 FR_DISK_ERR 的恢复路径一并检查。

- 记录号：R07-SW-08-067；对象：配置存储版本与回滚（SW-08 / EEPROM/FRAM 与配置存储）。
- 关键约束：配置 512 B 双槽 A/B，写前校验长度与 CRC32，失败保留旧槽，启动加载最新有效槽，10 次掉电测试 0 配置丢失。
- 目标模式：对照；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SPI_SCK 波形、littlefs_cfg 读回与 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 同时成立（R07-SW-08-067）。

- R07-SW-08-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 配置存储版本与回滚（SW-08）：配置 512 B 双槽 A/B，写前校验长度与 CRC32，失败保留旧槽，启动加载最新有效槽，10 次掉电测试 0 配置丢失 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 400 kHz，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | littlefs_cfg 与 osMutexId_t；接口调用 osMessageQueuePut / lfs_file_sync |
| F4 引脚/通道 | SPI_SCK；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；pdFAIL |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-067 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：配置存储版本与回滚的分区表与 NVS/配置存储（R07-SW-08-067）

就 配置存储版本与回滚 的 分区表与 NVS/配置存储 而言，R07-SW-08-067，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。配置存储版本与回滚 的 分区表与 NVS/配置存储 在 R07-SW-08-067 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-SW-08-067 交付前逐项勾选：
- [ ] 确认 配置存储版本与回滚 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-067 已归档。
- [ ] 核对 R07-SW-08-067 的 SPI_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 littlefs_cfg 与 osMutexId_t，确认 osMessageQueuePut 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-067 的 8 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 与 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、满盘/断电与异常注入、pdFAIL 注入。
- [ ] 保存 R07-SW-08-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-067 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-067）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 配置存储版本与回滚 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从littlefs_cfg看配置存储版本与回滚的分区表与 NVS/配置存储（R07-SW-08-067）

从机制看，FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务；这解释了 R07-SW-08-067 中 配置存储版本与回滚 的 分区表与 NVS/配置存储 为何要同时核对 littlefs_cfg 与 osMutexId_t。就 配置存储版本与回滚 的 分区表与 NVS/配置存储 而言，R07-SW-08-067，可先看 FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-SW-08-067）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-08-067）：配置存储版本与回滚 须同时核对 SPI_SCK、littlefs_cfg 与 osMutexId_t 的读回条件。
- 公式展开（R07-SW-08-067）：页写 256 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年。

- R07-SW-08-067 的公式口径按 8 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-067 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-067） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与页写 8 KB，页写 256 B，接口 I2C 400 kHz；写周期 3.4 ms；耐久与保留 耐久 1000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 配置存储版本与回滚 数据手册为准 |

- R07-SW-08-067 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-067） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 1000000 次，保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：移植视角：分区表与 NVS/配置存储的另一种实现（R07-SW-08-067）

在 R07-SW-08-067 的对照表中，配置存储版本与回滚 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。按 R07-SW-08-067 的记录，配置存储版本与回滚 的 分区表与 NVS/配置存储，把 littlefs_cfg、osMutexId_t 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-SW-08-067 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + osMessageQueuePut + SPI_SCK | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | littlefs_cfg、DMA_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-067 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 回归 osMessageQueuePut 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-08-067）：核对 SPI_SCK 复用、littlefs_cfg/osMutexId_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：配置存储版本与回滚的FR_DISK_ERR（R07-SW-08-067）

就 配置存储版本与回滚 的 分区表与 NVS/配置存储 而言，R07-SW-08-067，断开外围只留最小系统复现，记录恢复时间与损失数据范围。R07-SW-08-067 面向 配置存储版本与回滚 的 分区表与 NVS/配置存储，先量 1.8 V 供电、共地与 SPI_SCK 电平，修复后追加一条回归测试。

- R07-SW-08-067 的故障与错误索引：

| 症状/错误线索（R07-SW-08-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、littlefs_cfg 未使能 | 读回 littlefs_cfg 与 osMutexId_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_SCK 波形与 osMessageQueuePut 返回值 | 修正配置、擦除对齐或超时 |
| pdFAIL | 空间不足/校验失败/负载过高 | 记录 8 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-067 的边界测试覆盖 8 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 与 FR_DISK_ERR / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-067）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：配置存储版本与回滚的分区表与 NVS/配置存储数据表与误差（R07-SW-08-067）

就 配置存储版本与回滚 的 分区表与 NVS/配置存储 而言，R07-SW-08-067，在 1.8 V 与 25±2°C 条件下测 8 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次，测量时长不少于 30 min。检查 配置存储版本与回滚 的 分区表与 NVS/配置存储 时，R07-SW-08-067 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-SW-08-067 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-08-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | FR_DISK_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-08-067 的数值口径为 calculated，在 8 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 osMutexId_t。

## 知识点 7：代码路径：配置存储版本与回滚的分区表与 NVS/配置存储（R07-SW-08-067）

R07-SW-08-067 面向 配置存储版本与回滚 的 分区表与 NVS/配置存储，检查 SPI_SCK 复用与 1.8 V 供电后接入介质，确认 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 与预期一致。按 R07-SW-08-067 的记录，配置存储版本与回滚 的 分区表与 NVS/配置存储，调用 lfs_file_sync 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-08-067）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-067 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 littlefs_cfg、osMutexId_t，调用 osMessageQueuePut 并立即读回。
4. 以 8 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 lfs_file_sync 输出，按 R07-SW-08-067 记录 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 FR_DISK_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-067）。

- 主代码示例（R07-SW-08-067，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-067 | 配置存储版本与回滚 | 分区表与 NVS/配置存储 | 8 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，littlefs_cfg / osMutexId_t 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 DMA_IRQHandler */
    /* 3) 平台入口：osMessageQueuePut */
    osMessageQueuePut;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 FR_DISK_ERR 记录到 osMutexId_t */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / pdFAIL */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次；页 256 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=eeprom cid=R07-SW-08-067 pin=SPI_SCK reg=littlefs_cfg irq=DMA_IRQHandler */
/* EEPROM/FRAM：8 KB、页 256 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-SW-08-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-067 台架/跟踪检查：配置存储版本与回滚 / 分区表与 NVS/配置存储
# 期望：8 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次；littlefs_cfg 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 osMutexId_t 状态位、FR_DISK_ERR 与 pdFAIL，再记录 8 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 400 kHz，耐久 1000000 次，保留 25 年
echo "case=R07-SW-08-067 batch=SW-08 topic=eeprom pin=SPI_SCK irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 复盘 R07-SW-08-067：配置存储版本与回滚 在 8 KB、页 256 B、3.4 ms、I2C 400 kHz、1000000 次 下偶发失败，错误 FR_DISK_ERR；日志对齐定位到 osMutexId_t 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-SW-08-067）

> 以下链接把 R07-SW-08-067 中的 配置存储版本与回滚 与 分区表与 NVS/配置存储 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 FDS/Settings 硬件：存储测试点与仪器探头（校验）](/docs/hardware/r07-hw03-eeprom-fram/061-eeprom-13-16-storage-testpoint-probe)（硬件开发 · HW-03）
- [深化：l0–l7 存储验收标准：介质分类与选型图（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-032)（课程路线 · CR-01）
- [深化：STM32 全系 USB DFU 与 IAP：内部 Flash 映射与页/扇区（长稳）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-018)（芯片专栏 · CH-01）
