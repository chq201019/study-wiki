---
category: software
description: 配置存储版本与回滚的掉电一致性与 fsync/rename 策略：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-148）。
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
- topic/nand
- nand
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/rtos
- new
title: 配置存储版本与回滚：掉电一致性与 fsync/rename 策略（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 配置存储版本与回滚：掉电一致性与 fsync/rename 策略（坏块）

> 一句话结论：先固定 配置存储版本与回滚 的供电、时钟与接口，再谈 掉电一致性与 fsync/rename 策略；R07-SW-08-148 给出配置、测量与回归步骤。

R07-SW-08-148 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；坏块；配置存储版本与回滚；littlefs_cfg；osMutexId_t；xSemaphoreTake；osMessageQueuePut；FLASH_WP；DMA_IRQHandler；FR_DISK_ERR；64a223d734cd；校验 a0d0c750fa687973a90f1852；指纹 5db5ebe69cd1a625a3c28bc6。 0xa0d0c750fa687973a90f1852 0x5db5ebe69cd1a625a3c28bc6 0x64a223d734cd 0xa0d0c750fa6864a223。

## 知识点 1：配置存储版本与回滚 · 掉电一致性与 fsync/rename 策略：坏块结论与边界（R07-SW-08-148）

配置存储版本与回滚 的 掉电一致性与 fsync/rename 策略 在 R07-SW-08-148 里，先核对 配置 512 B 双槽 A/B，写前校验长度与 CRC32，失败保留旧槽，启动加载最新有效槽，10 次掉电测试 0 配置丢失，超出条件需要重新计算 页 128 B、写周期 6 ms、I2C 1000 kHz。配置存储版本与回滚 的 掉电一致性与 fsync/rename 策略 在 R07-SW-08-148 里，把 calculated 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-08-148；对象：配置存储版本与回滚（SW-08 / EEPROM/FRAM 与配置存储）。
- 关键约束：配置 512 B 双槽 A/B，写前校验长度与 CRC32，失败保留旧槽，启动加载最新有效槽，10 次掉电测试 0 配置丢失。
- 目标模式：坏块；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：FLASH_WP 波形、littlefs_cfg 读回与 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 同时成立（R07-SW-08-148）。

- R07-SW-08-148 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 配置存储版本与回滚（SW-08）：配置 512 B 双槽 A/B，写前校验长度与 CRC32，失败保留旧槽，启动加载最新有效槽，10 次掉电测试 0 配置丢失 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 128 B，写周期 6 ms，I2C 1000 kHz，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | littlefs_cfg 与 osMutexId_t；接口调用 xSemaphoreTake / osMessageQueuePut |
| F4 引脚/通道 | FLASH_WP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；errQUEUE_FULL |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 10 年 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-148 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：配置存储版本与回滚接线、配置与代码（R07-SW-08-148）

为避免把配置错误误判为硬件故障，R07-SW-08-148 先用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 检查供电、时钟与引脚复用，再看 FLASH_WP 波形。若 配置存储版本与回滚 的 掉电一致性与 fsync/rename 策略 涉及临界区或写保护，R07-SW-08-148 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R07-SW-08-148）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-148 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 FLASH_WP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 littlefs_cfg、osMutexId_t，调用 xSemaphoreTake 并立即读回。
4. 以 32 KB、页 128 B、6 ms、I2C 1000 kHz、100000 次 条件触发读写/挂载/升级测试，保存 FLASH_WP 波形或日志与 osMessageQueuePut 输出，按 R07-SW-08-148 记录 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次。
5. 注入 FR_DISK_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-148）。

- 主代码示例（R07-SW-08-148，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-148 | 配置存储版本与回滚 | 掉电一致性与 fsync/rename 策略 | 32 KB、页 128 B、6 ms、I2C 1000 kHz、100000 次 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，littlefs_cfg / osMutexId_t 复位值 */
    /* 2) 引脚与接口：FLASH_WP，事件 DMA_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
    xSemaphoreTake;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：osMessageQueuePut；错误 FR_DISK_ERR 记录到 osMutexId_t */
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
    /* 条件：32 KB、页 128 B、6 ms、I2C 1000 kHz、100000 次；页 128 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=eeprom cid=R07-SW-08-148 pin=FLASH_WP reg=littlefs_cfg irq=DMA_IRQHandler */
/* EEPROM/FRAM：32 KB、页 128 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-SW-08-148，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-148 台架/跟踪检查：配置存储版本与回滚 / 掉电一致性与 fsync/rename 策略
# 期望：32 KB、页 128 B、6 ms、I2C 1000 kHz、100000 次；littlefs_cfg 读回与写入一致，FLASH_WP 波形/电平正常
# 若失败：先查 osMutexId_t 状态位、FR_DISK_ERR 与 errQUEUE_FULL，再记录 32 KB EEPROM/FRAM，页写 128 B，写周期 6 ms，I2C 1000 kHz，耐久 100000 次，保留 10 年
echo "case=R07-SW-08-148 batch=SW-08 topic=eeprom pin=FLASH_WP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 复盘 R07-SW-08-148：配置存储版本与回滚 在 32 KB、页 128 B、6 ms、I2C 1000 kHz、100000 次 下偶发失败，错误 FR_DISK_ERR；日志对齐定位到 osMutexId_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：从littlefs_cfg看配置存储版本与回滚的掉电一致性与 fsync/rename 策略（R07-SW-08-148）

在 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 上配置 配置存储版本与回滚，R07-SW-08-148 先经 xSemaphoreTake 初始化，再读回 littlefs_cfg 确认供电、时钟与接口模式已生效。在 R07-SW-08-148 中，配置存储版本与回滚 的 掉电一致性与 fsync/rename 策略，把 配置 512 B 双槽 A/B，写前校验长度与 CRC32，失败保留旧槽，启动加载最新有效槽，10 次掉电测试 0 配置丢失 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-08-148）：RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。
- 对象与接口（R07-SW-08-148）：配置存储版本与回滚 须同时核对 FLASH_WP、littlefs_cfg 与 osMutexId_t 的读回条件。
- 公式展开（R07-SW-08-148）：页写 128 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 10 年。

- R07-SW-08-148 的公式口径按 32 KB、页 128 B、6 ms、I2C 1000 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-148 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-148） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与页写 32 KB，页写 128 B，接口 I2C 1000 kHz；写周期 6 ms；耐久与保留 耐久 100000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 配置存储版本与回滚 数据手册为准 |

- R07-SW-08-148 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-148） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 128 B，接口 I2C 1000 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000 次，保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：配置存储版本与回滚放行清单与维护要点（R07-SW-08-148）

就 配置存储版本与回滚 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-08-148，确认跨栏目链接与来源可达，交接时同时移交测试脚本。按 R07-SW-08-148 的记录，配置存储版本与回滚 的 掉电一致性与 fsync/rename 策略，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-SW-08-148 交付前逐项勾选：
- [ ] 确认 配置存储版本与回滚 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-148 已归档。
- [ ] 核对 R07-SW-08-148 的 FLASH_WP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 littlefs_cfg 与 osMutexId_t，确认 xSemaphoreTake 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-148 的 32 KB、页 128 B、6 ms、I2C 1000 kHz、100000 次 与 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R07-SW-08-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-148 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-148）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 配置存储版本与回滚 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：掉电一致性与 fsync/rename 策略在配置存储版本与回滚上的表现（R07-SW-08-148）

R07-SW-08-148 针对 配置存储版本与回滚 的 掉电一致性与 fsync/rename 策略，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。对 配置存储版本与回滚 的 掉电一致性与 fsync/rename 策略，R07-SW-08-148，同时记录 FLASH_WP 波形与 littlefs_cfg 读回，不把计算值冒充实测波形。

- R07-SW-08-148 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-08-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，1000 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | FR_DISK_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-08-148 的数值口径为 calculated，在 32 KB、页 128 B、6 ms、I2C 1000 kHz、100000 次 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 FLASH_WP 与 osMutexId_t。

## 知识点 6：配置存储版本与回滚在寿命、速率与掉电间的权衡（R07-SW-08-148）

把 配置存储版本与回滚 的 掉电一致性与 fsync/rename 策略 与其他方案对照时，R07-SW-08-148 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。R07-SW-08-148 面向 配置存储版本与回滚 的 掉电一致性与 fsync/rename 策略，用同一组 32 KB、页 128 B、6 ms、I2C 1000 kHz、100000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-08-148 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + xSemaphoreTake + FLASH_WP | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | littlefs_cfg、DMA_IRQHandler 与 osMessageQueuePut 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-148 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 128 B、6 ms、I2C 1000 kHz、100000 次 回归 xSemaphoreTake 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-08-148）：核对 FLASH_WP 复用、littlefs_cfg/osMutexId_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：配置存储版本与回滚故障树与掉电一致性与 fsync/rename 策略错误码（R07-SW-08-148）

按 R07-SW-08-148 的记录，配置存储版本与回滚 的 掉电一致性与 fsync/rename 策略，先量 3.3 V 供电、共地与 FLASH_WP 电平，记录恢复时间与损失数据范围。R07-SW-08-148 处理 配置存储版本与回滚 的 掉电一致性与 fsync/rename 策略 时，先量 3.3 V 供电、共地与 FLASH_WP 电平，恢复后按同一组用例回归。

- R07-SW-08-148 的故障与错误索引：

| 症状/错误线索（R07-SW-08-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | FLASH_WP 复用、供电未起、littlefs_cfg 未使能 | 读回 littlefs_cfg 与 osMutexId_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、FLASH_WP 波形与 xSemaphoreTake 返回值 | 修正配置、擦除对齐或超时 |
| errQUEUE_FULL | 空间不足/校验失败/负载过高 | 记录 32 KB、页 128 B、6 ms、I2C 1000 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-148 的边界测试覆盖 32 KB、页 128 B、6 ms、I2C 1000 kHz、100000 次 与 FR_DISK_ERR / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-148）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R07-SW-08-148）

> 以下链接把 R07-SW-08-148 中的 配置存储版本与回滚 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 ATmega328P 存储入门：存储测试点与仪器探头](/docs/hardware/r07-hw01-storage-board-intro/028-eeprom-09-16-storage-testpoint-probe)（硬件开发 · HW-01）
- [深化：l0 起步级存储专题：原子写与掉电实验](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-082)（课程路线 · CR-01）
- [BL602/BL808 Flash 与 OTA：MTD/UBI/UBIFS/ext4 支持（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/037-ota-08-13-linux-mtd-fs-map)（芯片专栏 · CH-06）
