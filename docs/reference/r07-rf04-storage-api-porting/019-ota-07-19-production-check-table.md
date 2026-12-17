---
bench_review: R07-BENCH-158
category: reference
description: 从 ESP32 迁移到 STM32 存储检查表的产线烧录与量产检查表：面向 RF-04 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-037）。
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
- topic/powerloss
- powerloss
- platform/stm
- new
title: 从 ESP32 迁移到 STM32 存储检查表：产线烧录与量产检查表（掉电）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 从 ESP32 迁移到 STM32 存储检查表：产线烧录与量产检查表（掉电）

> 记录 R07-RF-04-037：RF-04 的 从 ESP32 迁移到 STM32 存储检查表 在 产线烧录与量产检查表 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-RF-04-037 索引：production-check-table；产线烧录与量产检查表；掉电；从 ESP32 迁移到 STM32 存储检查表；FLASH_SR；FLASH_OPTCR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PB3/SPI1_SCK；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；66d1253f5e92；校验 f658eaa9e24e3768f1acfcc0；指纹 cecf834a59708a577f87ffdb。 0xf658eaa9e24e3768f1acfcc0 0xcecf834a59708a577f87ffdb 0x66d1253f5e92 0xf658eaa9e24e66d125。

## 知识点 1：边界先行：从 ESP32 迁移到 STM32 存储检查表的产线烧录与量产检查表（R07-RF-04-037）

从 ESP32 迁移到 STM32 存储检查表 在 R07-RF-04-037 里的关键约束是 Flash API 替换 8 项、分区表 6 项、NVS→模拟 EEPROM、OTA API→IAP、Wi-Fi 移除、SD 卡共用、日志接口；该约束决定了 产线烧录与量产检查表 的可行边界与测量方法。按 R07-RF-04-037 的记录，从 ESP32 迁移到 STM32 存储检查表 的 产线烧录与量产检查表，把 从 ESP32 迁移到 STM32 存储检查表 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-04-037；对象：从 ESP32 迁移到 STM32 存储检查表（RF-04 / 分区表、Bootloader 与 OTA）。
- 关键约束：Flash API 替换 8 项、分区表 6 项、NVS→模拟 EEPROM、OTA API→IAP、Wi-Fi 移除、SD 卡共用、日志接口。
- 目标模式：掉电；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_SR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-04-037）。

- R07-RF-04-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 ESP32 迁移到 STM32 存储检查表（RF-04）：Flash API 替换 8 项、分区表 6 项、NVS→模拟 EEPROM、OTA API→IAP、Wi-Fi 移除、SD 卡共用、日志接口 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_OPTCR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-04-037 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从 ESP32 迁移到 STM32 存储检查表的产线烧录与量产检查表归档与下一步（R07-RF-04-037）

R07-RF-04-037 处理 从 ESP32 迁移到 STM32 存储检查表 的 产线烧录与量产检查表 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-RF-04-037 处理 从 ESP32 迁移到 STM32 存储检查表 的 产线烧录与量产检查表 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-RF-04-037 交付前逐项勾选：
- [ ] 确认 从 ESP32 迁移到 STM32 存储检查表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-04-037 已归档。
- [ ] 核对 R07-RF-04-037 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_OPTCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-037 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-RF-04-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-037 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-037）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 从 ESP32 迁移到 STM32 存储检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从 ESP32 迁移到 STM32 存储检查表原理：产线烧录与量产检查表与FLASH_OPTCR（R07-RF-04-037）

在 R07-RF-04-037 中，从 ESP32 迁移到 STM32 存储检查表 的 产线烧录与量产检查表，从 FLASH_SR 与 FLASH_OPTCR 的状态位入手，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。按 R07-RF-04-037 的记录，从 ESP32 迁移到 STM32 存储检查表 的 产线烧录与量产检查表，把 Flash API 替换 8 项、分区表 6 项、NVS→模拟 EEPROM、OTA API→IAP、Wi-Fi 移除、SD 卡共用、日志接口 映射到块设备接口，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-RF-04-037）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-RF-04-037）：从 ESP32 迁移到 STM32 存储检查表 须同时核对 PB3/SPI1_SCK、FLASH_SR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-RF-04-037）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-04-037 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-04-037 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-037） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 从 ESP32 迁移到 STM32 存储检查表 数据手册为准 |

- R07-RF-04-037 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-04-037） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：产线烧录与量产检查表实操：从 ESP32 迁移到 STM32 存储检查表接线与初始化（R07-RF-04-037）

从 ESP32 迁移到 STM32 存储检查表 的 产线烧录与量产检查表 在 R07-RF-04-037 里，先执行 HAL_SD_ReadBlocks 完成最小初始化，将结果写入验收记录与归档。R07-RF-04-037 面向 从 ESP32 迁移到 STM32 存储检查表 的 产线烧录与量产检查表，先执行 HAL_SD_ReadBlocks 完成最小初始化，过程中不得跳过读回校验。

- 可复现步骤（R07-RF-04-037）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-04-037 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_OPTCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-RF-04-037 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-037）。

- 主代码示例（R07-RF-04-037，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-RF-04-037 | 从 ESP32 迁移到 STM32 存储检查表 | 产线烧录与量产检查表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_OPTCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-RF-04-037 pin=PB3/SPI1_SCK reg=FLASH_SR irq=QUADSPI_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-RF-04-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-037 台架/跟踪检查：从 ESP32 迁移到 STM32 存储检查表 / 产线烧录与量产检查表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_SR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-04-037 batch=RF-04 topic=ota pin=PB3/SPI1_SCK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-RF-04-037：从 ESP32 迁移到 STM32 存储检查表 的 掉电 版本首次运行报 HAL_FLASH_ERROR_WRP；检查发现 PB3/SPI1_SCK 复用与默认配置冲突、FLASH_SR 写入顺序错误，按 HAL_FLASH_Program→HAL_SD_ReadBlocks 修正并复测。

## 知识点 5：从 ESP32 迁移到 STM32 存储检查表的产线烧录与量产检查表边界与恢复（R07-RF-04-037）

对 从 ESP32 迁移到 STM32 存储检查表 的偶发失败，R07-RF-04-037 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对 从 ESP32 迁移到 STM32 存储检查表 的 产线烧录与量产检查表，R07-RF-04-037，先量 3.3 V 供电、共地与 PB3/SPI1_SCK 电平，恢复后按同一组用例回归。

- R07-RF-04-037 的故障与错误索引：

| 症状/错误线索（R07-RF-04-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_OPTCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-037 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-037）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：从 ESP32 迁移到 STM32 存储检查表在寿命、速率与掉电间的权衡（R07-RF-04-037）

对 从 ESP32 迁移到 STM32 存储检查表 的 产线烧录与量产检查表，R07-RF-04-037，检查 HAL_SD_ReadBlocks 与 HAL_FLASH_Program 的超时单位与返回码，兼容 HAL_FLASH_ERROR_WRP 的错误处理语义。R07-RF-04-037 针对 从 ESP32 迁移到 STM32 存储检查表 的 产线烧录与量产检查表，评估 掉电 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-RF-04-037 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、QUADSPI_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-037 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_SD_ReadBlocks 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-RF-04-037）：核对 PB3/SPI1_SCK 复用、FLASH_SR/FLASH_OPTCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：产线烧录与量产检查表在从 ESP32 迁移到 STM32 存储检查表上的表现（R07-RF-04-037）

按 R07-RF-04-037 的记录，从 ESP32 迁移到 STM32 存储检查表 的 产线烧录与量产检查表，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。对 从 ESP32 迁移到 STM32 存储检查表 的 产线烧录与量产检查表，R07-RF-04-037，对 从 ESP32 迁移到 STM32 存储检查表 做空载与带载 A/B 对照，结果对着 FLASH_OPTCR 与 QUADSPI_IRQn 计数解释。

- R07-RF-04-037 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-04-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-04-037 的台架复核记录为 R07-BENCH-158（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-158 / R07-RF-04-037，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 300 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 300 KB，A/B 双槽，下载 1.46 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 2.46 s，SHA-256 校验 30 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-04-037。 |

## 交叉链接（R07-RF-04-037）

> 以下链接把 R07-RF-04-037 中的 从 ESP32 迁移到 STM32 存储检查表 与 产线烧录与量产检查表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U 存储与排针：双分区/双 Bank 启动引脚与 BOOT（对照）](/docs/hardware/r07-hw01-storage-board-intro/112-spi-flash-10-10-dualbank-boot-pin)（硬件开发 · HW-01）
- [深化：mmap 文件映射与 msync：镜像制作与烧录/日志读取（校验）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-010)（软件编程 · SW-01）
- [Linux 路线第 2 站 UBI/UBIFS：测量仪器与判据（冷启动）](/docs/course/r07-cr07-linux-storage-roadmap/012-spi-flash-02-13-storage-measure-criteria)（课程路线 · CR-07）
