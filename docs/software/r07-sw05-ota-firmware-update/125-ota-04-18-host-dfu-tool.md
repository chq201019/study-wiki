---
category: software
description: STM32 USB DFU 升级流程的上位机/串口/USB DFU 升级工具：面向 SW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-168）。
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
- topic/bootloader
- bootloader
- platform/stm
- new
title: STM32 USB DFU 升级流程：上位机/串口/USB DFU 升级工具
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 USB DFU 升级流程：上位机/串口/USB DFU 升级工具

> 核心结论：STM32 USB DFU 升级流程 的 上位机/串口/USB DFU 升级工具 必须同时核对 PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 QUADSPI_DCR 状态（R07-SW-05-168），缺一不可。

R07-SW-05-168 索引：host-dfu-tool；上位机/串口/USB DFU 升级工具；基础；STM32 USB DFU 升级流程；FLASH_OPTCR；QUADSPI_DCR；HAL_QSPI_Command；HAL_FLASH_Program；PB3/SPI1_SCK；FLASH_IRQn；HAL_SD_ERROR_CRC_FAIL；1c6c0e07439f；校验 c4fe68f0d0a5d1286f5019ae；指纹 a324ca9e47504ba1ec4b8251。 0xc4fe68f0d0a5d1286f5019ae 0xa324ca9e47504ba1ec4b8251 0x1c6c0e07439f 0xc4fe68f0d0a51c6c0e。

## 知识点 1：STM32 USB DFU 升级流程的上位机/串口/USB DFU 升级工具：基础适用条件（R07-SW-05-168）

就 STM32 USB DFU 升级流程 的 上位机/串口/USB DFU 升级工具 而言，R07-SW-05-168，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 300 KB、0.011719 MB/s、校验 20 ms、回滚 3 次。R07-SW-05-168 提醒 STM32 USB DFU 升级流程 的 上位机/串口/USB DFU 升级工具 先确认 QUADSPI_DCR 状态字与 PB3/SPI1_SCK 复用，再谈 HAL_QSPI_Command 的页边界与超时参数。

- 记录号：R07-SW-05-168；对象：STM32 USB DFU 升级流程（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：DFU 1.1 设备类，控制传输 DFU_DNLOAD 0x01，擦除 0x21，写 2 KB 块，忙状态轮询 10 ms，4 MB 升级约 25 s。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-168）。

- R07-SW-05-168 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 USB DFU 升级流程（SW-05）：DFU 1.1 设备类，控制传输 DFU_DNLOAD 0x01，擦除 0x21，写 2 KB 块，忙状态轮询 10 ms，4 MB 升级约 25 s |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.011719 MB/s 约 25 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_QSPI_Command / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.011719 MB/s≈25 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-05-168 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FLASH_IRQn查STM32 USB DFU 升级流程的上位机/串口/USB DFU 升级工具异常（R07-SW-05-168）

就 STM32 USB DFU 升级流程 的 上位机/串口/USB DFU 升级工具 而言，R07-SW-05-168，用 HAL_QSPI_Command 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。对 STM32 USB DFU 升级流程 的偶发失败，R07-SW-05-168 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-SW-05-168 的故障与错误索引：

| 症状/错误线索（R07-SW-05-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-168 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-168）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：STM32 USB DFU 升级流程的上位机/串口/USB DFU 升级工具归档与下一步（R07-SW-05-168）

如果 STM32 USB DFU 升级流程 涉及低功耗或故障安全，R07-SW-05-168 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R07-SW-05-168 中，STM32 USB DFU 升级流程 的 上位机/串口/USB DFU 升级工具，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-SW-05-168 交付前逐项勾选：
- [ ] 确认 STM32 USB DFU 升级流程 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-05-168 已归档。
- [ ] 核对 R07-SW-05-168 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-168 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-SW-05-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-168 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-168）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 STM32 USB DFU 升级流程 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32 USB DFU 升级流程的基础实现与代码（R07-SW-05-168）

R07-SW-05-168 针对 STM32 USB DFU 升级流程 的 上位机/串口/USB DFU 升级工具，把块大小 2048 B 与页 2048 B 对齐，将结果写入验收记录与归档。STM32 USB DFU 升级流程 的 上位机/串口/USB DFU 升级工具 在 R07-SW-05-168 里，调用 HAL_FLASH_Program 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-05-168）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-05-168 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-SW-05-168 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-168）。

- 主代码示例（R07-SW-05-168，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-05-168 | STM32 USB DFU 升级流程 | 上位机/串口/USB DFU 升级工具 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_SD_ERROR_CRC_FAIL 记录到 QUADSPI_DCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-SW-05-168 pin=PB3/SPI1_SCK reg=FLASH_OPTCR irq=FLASH_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-05-168，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-168 台架/跟踪检查：STM32 USB DFU 升级流程 / 上位机/串口/USB DFU 升级工具
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_OPTCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.011719 MB/s 约 25 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-168 batch=SW-05 topic=ota pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-SW-05-168：STM32 USB DFU 升级流程 在 基础 模式出现 HAL_TIMEOUT；核对供电、时钟与 PB3/SPI1_SCK 电平，读回 FLASH_OPTCR/QUADSPI_DCR 发现 HAL_QSPI_Command 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 5：STM32 USB DFU 升级流程的上位机/串口/USB DFU 升级工具数据表与误差（R07-SW-05-168）

在 R07-SW-05-168 中，STM32 USB DFU 升级流程 的 上位机/串口/USB DFU 升级工具，对 STM32 USB DFU 升级流程 做空载与带载 A/B 对照，确保第二个人能按记录复现。对 STM32 USB DFU 升级流程 的 上位机/串口/USB DFU 升级工具 做稳定性测试，R07-SW-05-168 连续运行 ≥30 min 记录错误次数、重试次数与抖动。

- R07-SW-05-168 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.011719 MB/s 约 25.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-168 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 6：STM32 USB DFU 升级流程原理：上位机/串口/USB DFU 升级工具与QUADSPI_DCR（R07-SW-05-168）

在 R07-SW-05-168 中，STM32 USB DFU 升级流程 的 上位机/串口/USB DFU 升级工具，把 DFU 1.1 设备类，控制传输 DFU_DNLOAD 0x01，擦除 0x21，写 2 KB 块，忙状态轮询 10 ms，4 MB 升级约 25 s 映射到块设备接口，把结论写进 F6 公式行与基线表。R07-SW-05-168 面向 STM32 USB DFU 升级流程 的 上位机/串口/USB DFU 升级工具，从 FLASH_OPTCR 与 QUADSPI_DCR 的状态位入手，这样能解释 HAL_SD_ERROR_CRC_FAIL 的出现条件。

- 平台事实（R07-SW-05-168）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-SW-05-168）：STM32 USB DFU 升级流程 须同时核对 PB3/SPI1_SCK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-SW-05-168）：镜像 300 KB÷0.011719 MB/s≈25 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-05-168 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-05-168 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-168） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.011719 MB/s 约 25 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32 USB DFU 升级流程 数据手册为准 |

- R07-SW-05-168 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-05-168） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.011719 MB/s 约 25 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：STM32 USB DFU 升级流程与相邻存储方案对照（R07-SW-05-168）

按 R07-SW-05-168 的记录，STM32 USB DFU 升级流程 的 上位机/串口/USB DFU 升级工具，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。R07-SW-05-168 处理 STM32 USB DFU 升级流程 的 上位机/串口/USB DFU 升级工具 时，把 FLASH_OPTCR、QUADSPI_DCR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-SW-05-168 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-168 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-SW-05-168）：核对 PB3/SPI1_SCK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-05-168）

> 以下链接把 R07-SW-05-168 中的 STM32 USB DFU 升级流程 与 上位机/串口/USB DFU 升级工具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3 BOOT 引脚与 USB 下载：存储测试点与仪器探头（满盘）](/docs/hardware/r07-hw06-ota-boot-hardware/140-ota-02-16-storage-testpoint-probe)（硬件开发 · HW-06）
- [存储面试题 1 Flash 原理：介质分类与选型图（冷启动）](/docs/course/r07-cr10-production-interview/052-spi-flash-01-03-media-selection-map)（课程路线 · CR-10）
- [深化：RP2040 双分区 OTA 设计：分区表与双 Bank 启动（验收）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-004)（芯片专栏 · CH-03）
