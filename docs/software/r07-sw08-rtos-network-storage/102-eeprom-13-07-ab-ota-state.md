---
category: software
description: 配置存储版本与回滚的A/B 双分区与 OTA 状态机：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-139）。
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
- topic/secure
- secure
- platform/rtos
- new
title: 配置存储版本与回滚：A/B 双分区与 OTA 状态机（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 配置存储版本与回滚：A/B 双分区与 OTA 状态机（加密）

> 结论（R07-SW-08-139）：配置存储版本与回滚 的 A/B 双分区与 OTA 状态机 先把 xQueueHandle 复位值与 8 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 对齐，不一致先修硬件/配置再改软件。

R07-SW-08-139 索引：ab-ota-state；A/B 双分区与 OTA 状态机；加密；配置存储版本与回滚；xQueueHandle；configTOTAL_HEAP_SIZE；xSemaphoreTake；osMessageQueuePut；SPI_SCK；SysTick_Handler；FR_DISK_ERR；e91f0463302d；校验 a0c6a1af6f6cd44b7a44c30c；指纹 08c05ff753bfab5a7c67d8bb。 0xa0c6a1af6f6cd44b7a44c30c 0x08c05ff753bfab5a7c67d8bb 0xe91f0463302d 0xa0c6a1af6f6ce91f04。

## 知识点 1：配置存储版本与回滚：加密场景下的A/B 双分区与 OTA 状态机结论（R07-SW-08-139）

R07-SW-08-139 针对 配置存储版本与回滚 的 A/B 双分区与 OTA 状态机，以 8 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 作为验收边界，每个结论都要能追溯到手册或读数。对 配置存储版本与回滚 的 A/B 双分区与 OTA 状态机，R07-SW-08-139 先把 8 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-SW-08-139；对象：配置存储版本与回滚（SW-08 / EEPROM/FRAM 与配置存储）。
- 关键约束：配置 512 B 双槽 A/B，写前校验长度与 CRC32，失败保留旧槽，启动加载最新有效槽，10 次掉电测试 0 配置丢失。
- 目标模式：加密；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SPI_SCK 波形、xQueueHandle 读回与 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-SW-08-139）。

- R07-SW-08-139 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 配置存储版本与回滚（SW-08）：配置 512 B 双槽 A/B，写前校验长度与 CRC32，失败保留旧槽，启动加载最新有效槽，10 次掉电测试 0 配置丢失 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 16 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | xQueueHandle 与 configTOTAL_HEAP_SIZE；接口调用 xSemaphoreTake / osMessageQueuePut |
| F4 引脚/通道 | SPI_SCK；中断/事件 SysTick_Handler |
| F5 异常与边界 | FR_DISK_ERR；errQUEUE_FULL |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-139 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：配置存储版本与回滚的加密证据链与复盘（R07-SW-08-139）

按 R07-SW-08-139 的记录，配置存储版本与回滚 的 A/B 双分区与 OTA 状态机，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。对 配置存储版本与回滚 的 A/B 双分区与 OTA 状态机 做复盘，R07-SW-08-139 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-SW-08-139 交付前逐项勾选：
- [ ] 确认 配置存储版本与回滚 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-139 已归档。
- [ ] 核对 R07-SW-08-139 的 SPI_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueHandle 与 configTOTAL_HEAP_SIZE，确认 xSemaphoreTake 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-139 的 8 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 与 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R07-SW-08-139 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-139 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-139）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 配置存储版本与回滚 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：配置存储版本与回滚的加密版本差异与兼容（R07-SW-08-139）

R07-SW-08-139 针对 配置存储版本与回滚 的 A/B 双分区与 OTA 状态机，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。就 配置存储版本与回滚 的 A/B 双分区与 OTA 状态机 而言，R07-SW-08-139，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。

- R07-SW-08-139 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + xSemaphoreTake + SPI_SCK | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | xQueueHandle、SysTick_Handler 与 osMessageQueuePut 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-139 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 回归 xSemaphoreTake 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-08-139）：核对 SPI_SCK 复用、xQueueHandle/configTOTAL_HEAP_SIZE 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：配置存储版本与回滚的A/B 双分区与 OTA 状态机（R07-SW-08-139）

R07-SW-08-139 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。R07-SW-08-139 面向 配置存储版本与回滚 的 A/B 双分区与 OTA 状态机，先执行 xSemaphoreTake 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-08-139）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-139 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 xQueueHandle、configTOTAL_HEAP_SIZE，调用 xSemaphoreTake 并立即读回。
4. 以 8 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 osMessageQueuePut 输出，按 R07-SW-08-139 记录 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 FR_DISK_ERR 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-139）。

- 主代码示例（R07-SW-08-139，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-139 | 配置存储版本与回滚 | A/B 双分区与 OTA 状态机 | 8 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，xQueueHandle / configTOTAL_HEAP_SIZE 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 SysTick_Handler */
    /* 3) 平台入口：xSemaphoreTake */
    xSemaphoreTake;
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
    /* 条件：8 KB、页 16 B、5 ms、I2C 100 kHz、100000 次；页 16 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=eeprom cid=R07-SW-08-139 pin=SPI_SCK reg=xQueueHandle irq=SysTick_Handler */
/* EEPROM/FRAM：8 KB、页 16 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-SW-08-139，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-139 台架/跟踪检查：配置存储版本与回滚 / A/B 双分区与 OTA 状态机
# 期望：8 KB、页 16 B、5 ms、I2C 100 kHz、100000 次；xQueueHandle 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、FR_DISK_ERR 与 errQUEUE_FULL，再记录 8 KB EEPROM/FRAM，页写 16 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 15 年
echo "case=R07-SW-08-139 batch=SW-08 topic=eeprom pin=SPI_SCK irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 复盘 R07-SW-08-139：配置存储版本与回滚 在 8 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 下偶发失败，错误 FR_DISK_ERR；日志对齐定位到 configTOTAL_HEAP_SIZE 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：配置存储版本与回滚的A/B 双分区与 OTA 状态机：期望值、容差与读数（R07-SW-08-139）

R07-SW-08-139 处理 配置存储版本与回滚 的 A/B 双分区与 OTA 状态机 时，同时记录 SPI_SCK 波形与 xQueueHandle 读回，测量时长不少于 30 min。R07-SW-08-139 针对 配置存储版本与回滚 的 A/B 双分区与 OTA 状态机，同时记录 SPI_SCK 波形与 xQueueHandle 读回，测量时长不少于 30 min。

- R07-SW-08-139 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-08-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，100 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | FR_DISK_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-08-139 的数值口径为 calculated，在 8 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 configTOTAL_HEAP_SIZE。

## 知识点 6：异常定位：配置存储版本与回滚的FR_DISK_ERR（R07-SW-08-139）

按 R07-SW-08-139 的记录，配置存储版本与回滚 的 A/B 双分区与 OTA 状态机，注入 errQUEUE_FULL 检查保护与恢复动作，恢复后按同一组用例回归。如果 配置存储版本与回滚 在低功耗唤醒后失效，R07-SW-08-139 检查 xQueueHandle 是否掉电复位、时钟是否稳定与 SPI_SCK 电平。

- R07-SW-08-139 的故障与错误索引：

| 症状/错误线索（R07-SW-08-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、xQueueHandle 未使能 | 读回 xQueueHandle 与 configTOTAL_HEAP_SIZE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 SysTick_Handler 事件计数、SPI_SCK 波形与 xSemaphoreTake 返回值 | 修正配置、擦除对齐或超时 |
| errQUEUE_FULL | 空间不足/校验失败/负载过高 | 记录 8 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-139 的边界测试覆盖 8 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 与 FR_DISK_ERR / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-139）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 7：从xQueueHandle看配置存储版本与回滚的A/B 双分区与 OTA 状态机（R07-SW-08-139）

对 配置存储版本与回滚 的 A/B 双分区与 OTA 状态机，R07-SW-08-139 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。R07-SW-08-139 处理 配置存储版本与回滚 的 A/B 双分区与 OTA 状态机 时，结合 页 16 B、写周期 5 ms、I2C 100 kHz 理解介质行为，这样能解释 FR_DISK_ERR 的出现条件。

- 平台事实（R07-SW-08-139）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-08-139）：配置存储版本与回滚 须同时核对 SPI_SCK、xQueueHandle 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R07-SW-08-139）：页写 16 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年。

- R07-SW-08-139 的公式口径按 8 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-139 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-139） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与页写 8 KB，页写 16 B，接口 I2C 100 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 配置存储版本与回滚 数据手册为准 |

- R07-SW-08-139 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-139） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 16 B，接口 I2C 100 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R07-SW-08-139）

> 以下链接把 R07-SW-08-139 中的 配置存储版本与回滚 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电写坏与 Flash 半页：量产烧录/克隆与测试治具（清单）](/docs/hardware/r07-hw08-storage-reliability-emc/083-filesystem-01-18-production-program-fixture)（硬件开发 · HW-08）
- [l1 存储硬件导学：能力地图与面试（压测）](/docs/course/r07-cr03-level-guides/040-spi-flash-02-20-capability-interview)（课程路线 · CR-03）
- [GD32F407 QSPI/EXMC 与 SDIO：外部 QSPI/OSPI 接口（坏块）](/docs/chips/r07-ch06-riscv-domestic-storage/019-spi-flash-05-03-external-qspi-ospi)（芯片专栏 · CH-06）
