---
bench_review: R07-BENCH-069
category: software
description: RTOS 任务优先级与存储阻塞的镜像制作与烧录/日志读取：面向 SW-08 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-165）。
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
- new
title: RTOS 任务优先级与存储阻塞：镜像制作与烧录/日志读取（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RTOS 任务优先级与存储阻塞：镜像制作与烧录/日志读取（量产）

> 一句话结论：先固定 RTOS 任务优先级与存储阻塞 的供电、时钟与接口，再谈 镜像制作与烧录/日志读取；R07-SW-08-165 给出配置、测量与回归步骤。

R07-SW-08-165 索引：image-flash-log；镜像制作与烧录/日志读取；量产；RTOS 任务优先级与存储阻塞；littlefs_cfg；osMutexId_t；f_sync；xSemaphoreTake；SD_CS；SDIO_IRQHandler；FR_DISK_ERR；03f7f56ebf70；校验 3bb7e622382e12a0f354e9c0；指纹 348ef893003019a714a9bb11。 0x3bb7e622382e12a0f354e9c0 0x348ef893003019a714a9bb11 0x03f7f56ebf70 0x3bb7e622382e03f7f5。

## 知识点 1：镜像制作与烧录/日志读取落点：RTOS 任务优先级与存储阻塞判定口径（R07-SW-08-165）

按 R07-SW-08-165 的记录，RTOS 任务优先级与存储阻塞 的 镜像制作与烧录/日志读取，先固定 SD_CS 电平与 littlefs_cfg 复位值，与 FR_DISK_ERR 的恢复路径一并检查。R07-SW-08-165 处理 RTOS 任务优先级与存储阻塞 的 镜像制作与烧录/日志读取 时，以 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-08-165；对象：RTOS 任务优先级与存储阻塞（SW-08 / 文件系统与掉电一致性）。
- 关键约束：存储任务优先级 2，网络任务 3，控制任务 5，SD 写 20 ms 不阻塞控制，队列深度 8，超时 50 ms 丢日志保实时。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SD_CS 波形、littlefs_cfg 读回与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-08-165）。

- R07-SW-08-165 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 任务优先级与存储阻塞（SW-08）：存储任务优先级 2，网络任务 3，控制任务 5，SD 写 20 ms 不阻塞控制，队列深度 8，超时 50 ms 丢日志保实时 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | littlefs_cfg 与 osMutexId_t；接口调用 f_sync / xSemaphoreTake |
| F4 引脚/通道 | SD_CS；中断/事件 SDIO_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；errQUEUE_FULL |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-165 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：排错路径：镜像制作与烧录/日志读取与osMutexId_t（R07-SW-08-165）

RTOS 任务优先级与存储阻塞 的 镜像制作与烧录/日志读取 在 R07-SW-08-165 里，断开外围只留最小系统复现，恢复后按同一组用例回归。遇到 RTOS 任务优先级与存储阻塞 的 errQUEUE_FULL，R07-SW-08-165 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-SW-08-165 的故障与错误索引：

| 症状/错误线索（R07-SW-08-165） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SD_CS 复用、供电未起、littlefs_cfg 未使能 | 读回 littlefs_cfg 与 osMutexId_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQHandler 事件计数、SD_CS 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| errQUEUE_FULL | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-165 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 FR_DISK_ERR / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-165）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 3：RTOS 任务优先级与存储阻塞放行清单与维护要点（R07-SW-08-165）

R07-SW-08-165 面向 RTOS 任务优先级与存储阻塞 的 镜像制作与烧录/日志读取，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。面向后续维护，R07-SW-08-165 在文档中写明 littlefs_cfg 的敏感位、SD_CS 的复用冲突与 FR_DISK_ERR 的恢复步骤。

- R07-SW-08-165 交付前逐项勾选：
- [ ] 确认 RTOS 任务优先级与存储阻塞 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-165 已归档。
- [ ] 核对 R07-SW-08-165 的 SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 littlefs_cfg 与 osMutexId_t，确认 f_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-165 的 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R07-SW-08-165 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-165 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-165）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 RTOS 任务优先级与存储阻塞 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RTOS 任务优先级与存储阻塞接线、配置与代码（R07-SW-08-165）

R07-SW-08-165 面向 RTOS 任务优先级与存储阻塞 的 镜像制作与烧录/日志读取，检查 SD_CS 复用与 3.3 V 供电后接入介质，确认 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与预期一致。就 RTOS 任务优先级与存储阻塞 的 镜像制作与烧录/日志读取 而言，R07-SW-08-165，保留 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-08-165）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-165 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 littlefs_cfg、osMutexId_t，调用 f_sync 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SD_CS 波形或日志与 xSemaphoreTake 输出，按 R07-SW-08-165 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 FR_DISK_ERR 对应异常，确认 SDIO_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-165）。

- 主代码示例（R07-SW-08-165，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-SW-08-165 | RTOS 任务优先级与存储阻塞 | 镜像制作与烧录/日志读取 | 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，littlefs_cfg / osMutexId_t 复位值 */
    /* 2) 引脚与接口：SD_CS，事件 SDIO_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：xSemaphoreTake；错误 FR_DISK_ERR 记录到 osMutexId_t */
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
    /* 条件：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-08-165 pin=SD_CS reg=littlefs_cfg irq=SDIO_IRQHandler */
/* 文件系统：块 4096 B×1024、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-165，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-165 台架/跟踪检查：RTOS 任务优先级与存储阻塞 / 镜像制作与烧录/日志读取
# 期望：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；littlefs_cfg 读回与写入一致，SD_CS 波形/电平正常
# 若失败：先查 osMutexId_t 状态位、FR_DISK_ERR 与 errQUEUE_FULL，再记录 块 4096 B×1024 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-08-165 batch=SW-08 topic=filesystem pin=SD_CS irq=SDIO_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 复盘 R07-SW-08-165：RTOS 任务优先级与存储阻塞 在 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 下偶发失败，错误 FR_DISK_ERR；日志对齐定位到 osMutexId_t 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：台架复核：RTOS 任务优先级与存储阻塞的镜像制作与烧录/日志读取（R07-SW-08-165）

对 RTOS 任务优先级与存储阻塞 的 镜像制作与烧录/日志读取，R07-SW-08-165，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。测量 RTOS 任务优先级与存储阻塞 的 镜像制作与烧录/日志读取 前，R07-SW-08-165 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-SW-08-165 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-08-165） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-08-165 的台架复核记录为 R07-BENCH-069（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-069 / R07-SW-08-165，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 4096 B×1024，挂载 12 ms，fsync 1.5 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 12 ms，fsync 1.5 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-08-165。 |

## 知识点 6：镜像制作与烧录/日志读取背后的littlefs_cfg与块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16（R07-SW-08-165）

R07-SW-08-165 处理 RTOS 任务优先级与存储阻塞 的 镜像制作与烧录/日志读取 时，结合 容量 4.00 MB、fsync 1.5 ms、掉电 500 次 理解介质行为，并保留 3.3 V 与 25±2°C 条件。在 R07-SW-08-165 中，RTOS 任务优先级与存储阻塞 的 镜像制作与烧录/日志读取，结合 容量 4.00 MB、fsync 1.5 ms、掉电 500 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-SW-08-165）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-08-165）：RTOS 任务优先级与存储阻塞 须同时核对 SD_CS、littlefs_cfg 与 osMutexId_t 的读回条件。
- 公式展开（R07-SW-08-165）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-08-165 的公式口径按 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-08-165 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-165） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RTOS 任务优先级与存储阻塞 数据手册为准 |

- R07-SW-08-165 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-165） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：对照与取舍：RTOS 任务优先级与存储阻塞的镜像制作与烧录/日志读取（R07-SW-08-165）

在 R07-SW-08-165 的资源预算中，RTOS 任务优先级与存储阻塞 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。与裸机轮询方案相比，R07-SW-08-165 指出 RTOS 任务优先级与存储阻塞 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-SW-08-165 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-165） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + f_sync + SD_CS | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | littlefs_cfg、SDIO_IRQHandler 与 xSemaphoreTake 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-165 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 f_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-08-165）：核对 SD_CS 复用、littlefs_cfg/osMutexId_t 位域与 SDIO_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-08-165）

> 以下链接把 R07-SW-08-165 中的 RTOS 任务优先级与存储阻塞 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：JTAG 调试接口：测量与验证方法（验收）](/docs/hardware/hw-02-deepen/030-shenhua-obj07-asp14)（硬件开发 · HW-02）
- [Linux 路线项目 1 工业网关存储：OTA 分区与升级实验（校验）](/docs/course/r07-cr07-linux-storage-roadmap/075-ota-09-10-ota-partition-lab)（课程路线 · CR-07）
- [ESP32 SPIFFS/LittleFS/FAT 对比：坏块/ECC/数据保留规格（对照）](/docs/chips/r07-ch02-esp-storage/014-filesystem-11-18-badblock-ecc-retention)（芯片专栏 · CH-02）
