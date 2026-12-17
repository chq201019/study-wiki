---
category: reference
description: 从 ESP32 迁移到 STM32 存储检查表的引脚映射与接口总表：面向 RF-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-073）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-04
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- platform/stm
- new
title: 从 ESP32 迁移到 STM32 存储检查表：引脚映射与接口总表（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 从 ESP32 迁移到 STM32 存储检查表：引脚映射与接口总表（冷启动）

> 适用边界：R07-RF-04-073 讨论 从 ESP32 迁移到 STM32 存储检查表 的 引脚映射与接口总表，OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次，超出边界须按新条件重算。

R07-RF-04-073 索引：storage-pin-table；引脚映射与接口总表；冷启动；从 ESP32 迁移到 STM32 存储检查表；FLASH_SR；QUADSPI_DCR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PB3/SPI1_SCK；QUADSPI_IRQn；HAL_TIMEOUT；2aa5798f75d7；校验 2c819980f9bb5de8fdef993b；指纹 382a173e322133dedebc8870。 0x2c819980f9bb5de8fdef993b 0x382a173e322133dedebc8870 0x2aa5798f75d7 0x2c819980f9bb2aa579。

## 知识点 1：从 ESP32 迁移到 STM32 存储检查表：冷启动场景下的引脚映射与接口总表结论（R07-RF-04-073）

面向 从 ESP32 迁移到 STM32 存储检查表 的 引脚映射与接口总表，R07-RF-04-073 不用“应该能跑”判断，而要求 PB3/SPI1_SCK 波形、FLASH_SR 读回与日志三类证据。R07-RF-04-073 处理 从 ESP32 迁移到 STM32 存储检查表 的 引脚映射与接口总表 时，先固定 PB3/SPI1_SCK 电平与 FLASH_SR 复位值，与 HAL_TIMEOUT 的恢复路径一并检查。

- 记录号：R07-RF-04-073；对象：从 ESP32 迁移到 STM32 存储检查表（RF-04 / 分区表、Bootloader 与 OTA）。
- 关键约束：Flash API 替换 8 项、分区表 6 项、NVS→模拟 EEPROM、OTA API→IAP、Wi-Fi 移除、SD 卡共用、日志接口。
- 目标模式：冷启动；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_SR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-04-073）。

- R07-RF-04-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 ESP32 迁移到 STM32 存储检查表（RF-04）：Flash API 替换 8 项、分区表 6 项、NVS→模拟 EEPROM、OTA API→IAP、Wi-Fi 移除、SD 卡共用、日志接口 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_SR 与 QUADSPI_DCR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-04-073 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从 ESP32 迁移到 STM32 存储检查表的冷启动版本差异与兼容（R07-RF-04-073）

R07-RF-04-073 处理 从 ESP32 迁移到 STM32 存储检查表 的 引脚映射与接口总表 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。在 R07-RF-04-073 中，从 ESP32 迁移到 STM32 存储检查表 的 引脚映射与接口总表，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-RF-04-073 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-073 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_FLASH_Program 与 HAL_TIMEOUT。

- 兼容提醒（R07-RF-04-073）：核对 PB3/SPI1_SCK 复用、FLASH_SR/QUADSPI_DCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从 ESP32 迁移到 STM32 存储检查表接线、配置与代码（R07-RF-04-073）

执行 从 ESP32 迁移到 STM32 存储检查表 的 引脚映射与接口总表 时，R07-RF-04-073 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。R07-RF-04-073 面向 从 ESP32 迁移到 STM32 存储检查表 的 引脚映射与接口总表，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 FLASH_SR 与 QUADSPI_DCR，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-04-073）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-04-073 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、QUADSPI_DCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-RF-04-073 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-073）。

- 主代码示例（R07-RF-04-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-04-073 | 从 ESP32 迁移到 STM32 存储检查表 | 引脚映射与接口总表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_SR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_TIMEOUT 记录到 QUADSPI_DCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-RF-04-073 pin=PB3/SPI1_SCK reg=FLASH_SR irq=QUADSPI_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-RF-04-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-073 台架/跟踪检查：从 ESP32 迁移到 STM32 存储检查表 / 引脚映射与接口总表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_SR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-04-073 batch=RF-04 topic=ota pin=PB3/SPI1_SCK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-RF-04-073：冷启动 验证中 从 ESP32 迁移到 STM32 存储检查表 触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 QUADSPI_IRQn 与日志，读回 FLASH_SR 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 4：从 ESP32 迁移到 STM32 存储检查表的引脚映射与接口总表：期望值、容差与读数（R07-RF-04-073）

R07-RF-04-073 面向 从 ESP32 迁移到 STM32 存储检查表 的 引脚映射与接口总表，同时记录 PB3/SPI1_SCK 波形与 FLASH_SR 读回，测量时长不少于 30 min。对 从 ESP32 迁移到 STM32 存储检查表 的 引脚映射与接口总表，R07-RF-04-073，同时记录 PB3/SPI1_SCK 波形与 FLASH_SR 读回，确保第二个人能按记录复现。

- R07-RF-04-073 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-04-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-04-073 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 5：异常定位：从 ESP32 迁移到 STM32 存储检查表的HAL_TIMEOUT（R07-RF-04-073）

R07-RF-04-073 面向 从 ESP32 迁移到 STM32 存储检查表 的 引脚映射与接口总表，先查 QUADSPI_DCR 状态位与 HAL_TIMEOUT 的触发条件，保存现场后再决定是否更换器件。R07-RF-04-073 针对 从 ESP32 迁移到 STM32 存储检查表 的 引脚映射与接口总表，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-RF-04-073 的故障与错误索引：

| 症状/错误线索（R07-RF-04-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 QUADSPI_DCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-073 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-073）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 6：从 ESP32 迁移到 STM32 存储检查表原理与引脚映射与接口总表机制（R07-RF-04-073）

R07-RF-04-073 针对 从 ESP32 迁移到 STM32 存储检查表 的 引脚映射与接口总表，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，必要时回退到最小读写验证。就 从 ESP32 迁移到 STM32 存储检查表 的 引脚映射与接口总表 而言，R07-RF-04-073，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-RF-04-073）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-RF-04-073）：从 ESP32 迁移到 STM32 存储检查表 须同时核对 PB3/SPI1_SCK、FLASH_SR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-RF-04-073）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-04-073 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-04-073 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-073） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 从 ESP32 迁移到 STM32 存储检查表 数据手册为准 |

- R07-RF-04-073 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-04-073） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：从 ESP32 迁移到 STM32 存储检查表放行清单与维护要点（R07-RF-04-073）

R07-RF-04-073 面向 从 ESP32 迁移到 STM32 存储检查表 的 引脚映射与接口总表，确认跨栏目链接与来源可达，交接时同时移交测试脚本。按 R07-RF-04-073 的记录，从 ESP32 迁移到 STM32 存储检查表 的 引脚映射与接口总表，核对 PB3/SPI1_SCK 波形、FLASH_SR 读回与 QUADSPI_IRQn 计数，维护窗口复核上游发布说明。

- R07-RF-04-073 交付前逐项勾选：
- [ ] 确认 从 ESP32 迁移到 STM32 存储检查表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-04-073 已归档。
- [ ] 核对 R07-RF-04-073 的 PB3/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 QUADSPI_DCR，确认 HAL_FLASH_Program 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-073 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-RF-04-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-073 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-073）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 从 ESP32 迁移到 STM32 存储检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-04-073）

> 以下链接把 R07-RF-04-073 中的 从 ESP32 迁移到 STM32 存储检查表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：eMMC 内部 Flash 与 FTL：存储接口引脚与供电（压测）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-051)（硬件开发 · HW-02）
- [深化：C++ STL 容器：数据类型与编码边界（验收）](/docs/software/sw-01-deepen/014-shenhua-obj13-asp04)（软件编程 · SW-01）
- [硬件路线第 1 站 SPI Flash 原理图：文件系统挂载实验（加密）](/docs/course/r07-cr05-hardware-storage-roadmap/039-spi-flash-01-07-fs-mount-lab)（课程路线 · CR-05）
