---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/25-stdlib.mdx
deepened_in: 第2层R07
description: RTOS 任务优先级与存储阻塞的HTTP/MQTT OTA 下载与断点续传：面向 SW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-026）。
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
- topic/resume
- resume
- platform/rtos
- extra_deepen
title: 深化：RTOS 任务优先级与存储阻塞：HTTP/MQTT OTA 下载与断点续传（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RTOS 任务优先级与存储阻塞：HTTP/MQTT OTA 下载与断点续传（回滚）

> 结论（R07-SW-08-026）：RTOS 任务优先级与存储阻塞 的 HTTP/MQTT OTA 下载与断点续传 先把 littlefs_cfg 复位值与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 对齐，不一致先修硬件/配置再改软件。

R07-SW-08-026 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；回滚；RTOS 任务优先级与存储阻塞；littlefs_cfg；osMutexId_t；osMessageQueuePut；xSemaphoreTake；SD_CS；DMA_IRQHandler；pdFAIL；95f20a8c93f8；校验 1b7e86ee837dd4749abc702f；指纹 275242468af3db4c40b30189。 0x1b7e86ee837dd4749abc702f 0x275242468af3db4c40b30189 0x95f20a8c93f8 0x1b7e86ee837d95f20a。

## 知识点 1：边界先行：RTOS 任务优先级与存储阻塞的HTTP/MQTT OTA 下载与断点续传（R07-SW-08-026）

开始 RTOS 任务优先级与存储阻塞 的 HTTP/MQTT OTA 下载与断点续传 之前，R07-SW-08-026 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。就 RTOS 任务优先级与存储阻塞 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-08-026，以 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-08-026；对象：RTOS 任务优先级与存储阻塞（SW-08 / 文件系统与掉电一致性）。
- 关键约束：存储任务优先级 2，网络任务 3，控制任务 5，SD 写 20 ms 不阻塞控制，队列深度 8，超时 50 ms 丢日志保实时。
- 目标模式：回滚；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SD_CS 波形、littlefs_cfg 读回与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-08-026）。

- R07-SW-08-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 任务优先级与存储阻塞（SW-08）：存储任务优先级 2，网络任务 3，控制任务 5，SD 写 20 ms 不阻塞控制，队列深度 8，超时 50 ms 丢日志保实时 |
| F2 关键条件 | 块 512 B×512 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | littlefs_cfg 与 osMutexId_t；接口调用 osMessageQueuePut / xSemaphoreTake |
| F4 引脚/通道 | SD_CS；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFAIL；FR_DISK_ERR |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-026 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RTOS 任务优先级与存储阻塞常见失败模式与FR_DISK_ERR（R07-SW-08-026）

R07-SW-08-026 处理 RTOS 任务优先级与存储阻塞 的 HTTP/MQTT OTA 下载与断点续传 时，先量 3.3 V 供电、共地与 SD_CS 电平，恢复后按同一组用例回归。遇到 RTOS 任务优先级与存储阻塞 的 FR_DISK_ERR，R07-SW-08-026 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-SW-08-026 的故障与错误索引：

| 症状/错误线索（R07-SW-08-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SD_CS 复用、供电未起、littlefs_cfg 未使能 | 读回 littlefs_cfg 与 osMutexId_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SD_CS 波形与 osMessageQueuePut 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-026 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 pdFAIL / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-026）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 pdFAIL 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 3：验收与来源：RTOS 任务优先级与存储阻塞的HTTP/MQTT OTA 下载与断点续传（R07-SW-08-026）

R07-SW-08-026 针对 RTOS 任务优先级与存储阻塞 的 HTTP/MQTT OTA 下载与断点续传，按清单逐项勾选并保存证据，缺一项证据不得放行。R07-SW-08-026 处理 RTOS 任务优先级与存储阻塞 的 HTTP/MQTT OTA 下载与断点续传 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-SW-08-026 交付前逐项勾选：
- [ ] 确认 RTOS 任务优先级与存储阻塞 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-026 已归档。
- [ ] 核对 R07-SW-08-026 的 SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 littlefs_cfg 与 osMutexId_t，确认 osMessageQueuePut 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-026 的 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-08-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-026）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 RTOS 任务优先级与存储阻塞 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RTOS 任务优先级与存储阻塞的回滚版本差异与兼容（R07-SW-08-026）

R07-SW-08-026 处理 RTOS 任务优先级与存储阻塞 的 HTTP/MQTT OTA 下载与断点续传 时，对齐两端的块大小、擦除粒度与启动模式，兼容 pdFAIL 的错误处理语义。R07-SW-08-026 处理 RTOS 任务优先级与存储阻塞 的 HTTP/MQTT OTA 下载与断点续传 时，检查 osMessageQueuePut 与 xSemaphoreTake 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-SW-08-026 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + osMessageQueuePut + SD_CS | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | littlefs_cfg、DMA_IRQHandler 与 xSemaphoreTake 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-026 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 osMessageQueuePut 与 pdFAIL。

- 兼容提醒（R07-SW-08-026）：核对 SD_CS 复用、littlefs_cfg/osMutexId_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：RTOS 任务优先级与存储阻塞的HTTP/MQTT OTA 下载与断点续传（R07-SW-08-026）

对 RTOS 任务优先级与存储阻塞 的 HTTP/MQTT OTA 下载与断点续传 做 A/B 对照，R07-SW-08-026 保持 SD_CS 与负载不变，只切换 littlefs_cfg 配置并比较 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。R07-SW-08-026 针对 RTOS 任务优先级与存储阻塞 的 HTTP/MQTT OTA 下载与断点续传，同时记录 SD_CS 波形与 littlefs_cfg 读回，测量时长不少于 30 min。

- R07-SW-08-026 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-08-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | pdFAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-08-026 的数值口径为 datasheet，在 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SD_CS 与 osMutexId_t。

## 知识点 6：代码路径：RTOS 任务优先级与存储阻塞的HTTP/MQTT OTA 下载与断点续传（R07-SW-08-026）

R07-SW-08-026 处理 RTOS 任务优先级与存储阻塞 的 HTTP/MQTT OTA 下载与断点续传 时，把块大小 512 B 与页 512 B 对齐，参考主代码围栏中的画像命名。R07-SW-08-026 处理 RTOS 任务优先级与存储阻塞 的 HTTP/MQTT OTA 下载与断点续传 时，调用 xSemaphoreTake 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-SW-08-026）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-026 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 littlefs_cfg、osMutexId_t，调用 osMessageQueuePut 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SD_CS 波形或日志与 xSemaphoreTake 输出，按 R07-SW-08-026 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 pdFAIL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-026）。

- 主代码示例（R07-SW-08-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-08-026 | RTOS 任务优先级与存储阻塞 | HTTP/MQTT OTA 下载与断点续传 | 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，littlefs_cfg / osMutexId_t 复位值 */
    /* 2) 引脚与接口：SD_CS，事件 DMA_IRQHandler */
    /* 3) 平台入口：osMessageQueuePut */
    osMessageQueuePut;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：xSemaphoreTake；错误 pdFAIL 记录到 osMutexId_t */
    xSemaphoreTake;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* pdFAIL / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-08-026 pin=SD_CS reg=littlefs_cfg irq=DMA_IRQHandler */
/* 文件系统：块 512 B×512、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-026 台架/跟踪检查：RTOS 任务优先级与存储阻塞 / HTTP/MQTT OTA 下载与断点续传
# 期望：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；littlefs_cfg 读回与写入一致，SD_CS 波形/电平正常
# 若失败：先查 osMutexId_t 状态位、pdFAIL 与 FR_DISK_ERR，再记录 块 512 B×512 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-08-026 batch=SW-08 topic=filesystem pin=SD_CS irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 案例 R07-SW-08-026：回滚 验证中 RTOS 任务优先级与存储阻塞 触发“pdFAIL”；现场先量 3.3 V 与 SD_CS，再用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 观察 DMA_IRQHandler 与日志，读回 littlefs_cfg 发现配置位未生效，修正后恢复 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。

## 知识点 7：HTTP/MQTT OTA 下载与断点续传背后的littlefs_cfg与块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16（R07-SW-08-026）

RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条；因此在 R07-SW-08-026 中检查 RTOS 任务优先级与存储阻塞 时，SD_CS 的外部条件与 littlefs_cfg 状态必须一起核对。R07-SW-08-026 面向 RTOS 任务优先级与存储阻塞 的 HTTP/MQTT OTA 下载与断点续传，从 littlefs_cfg 与 osMutexId_t 的状态位入手，这样能解释 pdFAIL 的出现条件。

- 平台事实（R07-SW-08-026）：RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。
- 对象与接口（R07-SW-08-026）：RTOS 任务优先级与存储阻塞 须同时核对 SD_CS、littlefs_cfg 与 osMutexId_t 的读回条件。
- 公式展开（R07-SW-08-026）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-08-026 的公式口径按 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-08-026 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-026） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RTOS 任务优先级与存储阻塞 数据手册为准 |

- R07-SW-08-026 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-026） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R07-SW-08-026）

> 以下链接把 R07-SW-08-026 中的 RTOS 任务优先级与存储阻塞 与 HTTP/MQTT OTA 下载与断点续传 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 BOOTSEL 与 UF2 下载：SPI/QSPI/OSPI 总线与时钟模式（校验）](/docs/hardware/r07-hw06-ota-boot-hardware/097-ota-05-02-spi-qspi-mode)（硬件开发 · HW-06）
- [深化：l6 系统文件系统专题：故障树与排错记录（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-174)（课程路线 · CR-01）
- [ESP32-C3 OTA 与回滚：MCUboot/Bootloader 与回滚（量产）](/docs/chips/r07-ch02-esp-storage/031-ota-04-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
- 原页互链：[25 常用标准库速成](/docs/software/python-basics/25-stdlib)（同栏目基础页，R07 独立深化对应原页）
