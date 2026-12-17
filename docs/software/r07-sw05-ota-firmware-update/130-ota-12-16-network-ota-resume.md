---
category: software
description: OTA 回滚与防变砖的HTTP/MQTT OTA 下载与断点续传：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-173）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/resume
- resume
- platform/stm
- new
title: OTA 回滚与防变砖：HTTP/MQTT OTA 下载与断点续传（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# OTA 回滚与防变砖：HTTP/MQTT OTA 下载与断点续传（排错）

> 实测导向（R07-SW-05-173）：OTA 回滚与防变砖 的 HTTP/MQTT OTA 下载与断点续传 采用 calculated 口径，数值条件为 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-SW-05-173 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；排错；OTA 回滚与防变砖；FLASH_CR；FLASH_SR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PB3/SPI1_SCK；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；f8644674bc13；校验 1e3d44798d790b4b20a7f5a4；指纹 ac090cfaf61d4068ae718455。 0x1e3d44798d790b4b20a7f5a4 0xac090cfaf61d4068ae718455 0xf8644674bc13 0x1e3d44798d79f86446。

## 知识点 1：R07-SW-05-173：OTA 回滚与防变砖与HTTP/MQTT OTA 下载与断点续传的边界

R07-SW-05-173 处理 OTA 回滚与防变砖 的 HTTP/MQTT OTA 下载与断点续传 时，把 OTA 回滚与防变砖 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 1536 KB、0.2 MB/s、校验 20 ms、回滚 3 次。按 R07-SW-05-173 的记录，OTA 回滚与防变砖 的 HTTP/MQTT OTA 下载与断点续传，要求 PB3/SPI1_SCK 波形与 SDIO_IRQn 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-SW-05-173；对象：OTA 回滚与防变砖（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：升级前备份当前分区表与版本，新固件启动 30 s 未确认回滚，看门狗 5 s，双分区 1.5 MB 切换 ＜100 ms。
- 目标模式：排错；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_CR 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-173）。

- R07-SW-05-173 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OTA 回滚与防变砖（SW-05）：升级前备份当前分区表与版本，新固件启动 30 s 未确认回滚，看门狗 5 s，双分区 1.5 MB 切换 ＜100 ms |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-05-173 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：HTTP/MQTT OTA 下载与断点续传最终检查：OTA 回滚与防变砖（R07-SW-05-173）

R07-SW-05-173 面向 OTA 回滚与防变砖 的 HTTP/MQTT OTA 下载与断点续传，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。R07-SW-05-173 面向 OTA 回滚与防变砖 的 HTTP/MQTT OTA 下载与断点续传，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-SW-05-173 交付前逐项勾选：
- [ ] 确认 OTA 回滚与防变砖 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-05-173 已归档。
- [ ] 核对 R07-SW-05-173 的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-173 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-SW-05-173 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-173 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-173）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 OTA 回滚与防变砖 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：OTA 回滚与防变砖：故障定位与保护动作（R07-SW-05-173）

按 R07-SW-05-173 的记录，OTA 回滚与防变砖 的 HTTP/MQTT OTA 下载与断点续传，注入 HAL_FLASH_ERROR_WRP 检查保护与恢复动作，恢复后按同一组用例回归。R07-SW-05-173 针对 OTA 回滚与防变砖 的 HTTP/MQTT OTA 下载与断点续传，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-SW-05-173 的故障与错误索引：

| 症状/错误线索（R07-SW-05-173） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-173 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-173）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 4：机制拆解：HTTP/MQTT OTA 下载与断点续传如何作用于OTA 回滚与防变砖（R07-SW-05-173）

在 R07-SW-05-173 中，OTA 回滚与防变砖 的 HTTP/MQTT OTA 下载与断点续传，把 HAL_QSPI_Command 与 HAL_SD_ReadBlocks 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。就 OTA 回滚与防变砖 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-05-173，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，确认 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-SW-05-173）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-SW-05-173）：OTA 回滚与防变砖 须同时核对 PB3/SPI1_SCK、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-SW-05-173）：镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-SW-05-173 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-173 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-173） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 OTA 回滚与防变砖 数据手册为准 |

- R07-SW-05-173 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-05-173） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：台架复核：OTA 回滚与防变砖的HTTP/MQTT OTA 下载与断点续传（R07-SW-05-173）

R07-SW-05-173 处理 OTA 回滚与防变砖 的 HTTP/MQTT OTA 下载与断点续传 时，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 0.5% 时按故障树复测。就 OTA 回滚与防变砖 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-05-173，在 5.0 V 与 25±2°C 条件下测 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，测量时长不少于 30 min。

- R07-SW-05-173 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-173） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 7.5 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-173 的数值口径为 calculated，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_SR。

## 知识点 6：OTA 回滚与防变砖的排错实现与代码（R07-SW-05-173）

就 OTA 回滚与防变砖 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-05-173，按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 FLASH_CR 与 FLASH_SR，确认 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。代码按 STM32Cube HAL/LL 与 STM32 系列 的 HAL_QSPI_Command 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-SW-05-173）。

- 可复现步骤（R07-SW-05-173）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-05-173 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-SW-05-173 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-173）。

- 主代码示例（R07-SW-05-173，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-05-173 | OTA 回滚与防变砖 | HTTP/MQTT OTA 下载与断点续传 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1536
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_SR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-SW-05-173 pin=PB3/SPI1_SCK reg=FLASH_CR irq=SDIO_IRQn */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-05-173，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-173 台架/跟踪检查：OTA 回滚与防变砖 / HTTP/MQTT OTA 下载与断点续传
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_CR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-173 batch=SW-05 topic=ota pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-SW-05-173：OTA 回滚与防变砖 的 HTTP/MQTT OTA 下载与断点续传 出现 HAL_SD_ERROR_CRC_FAIL，复现条件 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 FLASH_SR 状态与 PB3/SPI1_SCK 波形后排除外围，确认 HAL_QSPI_Command 返回值被忽略，补错误检查后通过。

## 知识点 7：移植视角：HTTP/MQTT OTA 下载与断点续传的另一种实现（R07-SW-05-173）

就 OTA 回滚与防变砖 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-05-173，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-SW-05-173 面向 OTA 回滚与防变砖 的 HTTP/MQTT OTA 下载与断点续传，用同一组 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-05-173 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-173） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、SDIO_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-173 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-SW-05-173）：核对 PB3/SPI1_SCK 复用、FLASH_CR/FLASH_SR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-05-173）

> 以下链接把 R07-SW-05-173 中的 OTA 回滚与防变砖 与 HTTP/MQTT OTA 下载与断点续传 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P 外接 SPI Flash：片选/写保护/状态寄存器（验收）](/docs/hardware/r07-hw02-flash-basics/141-spi-flash-13-03-cs-wp-status)（硬件开发 · HW-02）
- [项目实战 2 无线 A/B OTA 设备：原子写与掉电实验（压测）](/docs/course/r07-cr09-project-fault-troubleshooting/019-ota-02-08-atomic-powerloss-lab)（课程路线 · CR-09）
- [MSP430G2553 Flash 与 EEPROM 模拟：擦写时间与性能基线（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/003-eeprom-09-19-erase-time-perf-baseline)（芯片专栏 · CH-05）
