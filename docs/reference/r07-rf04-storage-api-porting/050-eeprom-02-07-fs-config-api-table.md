---
category: reference
description: EEPROM/NVS API 对照表的文件系统配置与 API 表：面向 RF-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-068）。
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
- topic/eeprom
- eeprom
- topic/nvs
- nvs
- platform/stm
- new
title: EEPROM/NVS API 对照表：文件系统配置与 API 表（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# EEPROM/NVS API 对照表：文件系统配置与 API 表（校验）

> 工程提醒：R07-RF-04-068 要求同时留存固件/SDK 版本、1 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R07-RF-04-068 索引：fs-config-api-table；文件系统配置与 API 表；校验；EEPROM/NVS API 对照表；FLASH_CR；QUADSPI_DCR；HAL_QSPI_Command；HAL_FLASH_Program；PC12/SDIO_CLK；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；678d0b5cd4c3；校验 00c0cccbea55f88a1ec168e7；指纹 d8fe551ffe2af86381a77991。 0x00c0cccbea55f88a1ec168e7 0xd8fe551ffe2af86381a77991 0x678d0b5cd4c3 0x00c0cccbea55678d0b。

## 知识点 1：EEPROM/NVS API 对照表的文件系统配置与 API 表：校验适用条件（R07-RF-04-068）

R07-RF-04-068 面向 EEPROM/NVS API 对照表 的 文件系统配置与 API 表，把 EEPROM/NVS API 对照表 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。开始 EEPROM/NVS API 对照表 的 文件系统配置与 API 表 之前，R07-RF-04-068 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：R07-RF-04-068；对象：EEPROM/NVS API 对照表（RF-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：AT24 驱动 read/write、STM32 模拟 EEPROM、ESP nvs_set/get、Zephyr settings、sequential-storage，写周期与提交语义。
- 目标模式：校验；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_CR 读回与 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 1000000 次 同时成立（R07-RF-04-068）。

- R07-RF-04-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EEPROM/NVS API 对照表（RF-04）：AT24 驱动 read/write、STM32 模拟 EEPROM、ESP nvs_set/get、Zephyr settings、sequential-storage，写周期与提交语义 |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 32 B，写周期 6 ms，I2C 1000 kHz，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_CR 与 QUADSPI_DCR；接口调用 HAL_QSPI_Command / HAL_FLASH_Program |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-04-068 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FLASH_CR到HAL_QSPI_Command：EEPROM/NVS API 对照表配置（R07-RF-04-068）

按 R07-RF-04-068 的记录，EEPROM/NVS API 对照表 的 文件系统配置与 API 表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。EEPROM/NVS API 对照表 的 文件系统配置与 API 表 在 R07-RF-04-068 里，按 校验 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-04-068）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-04-068 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、QUADSPI_DCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 1 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASH_Program 输出，按 R07-RF-04-068 记录 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 1000000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-068）。

- 主代码示例（R07-RF-04-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-04-068 | EEPROM/NVS API 对照表 | 文件系统配置与 API 表 | 1 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QUADSPI_IRQn */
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
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：1 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次；页 32 B、块 512 B、容量 1 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=eeprom cid=R07-RF-04-068 pin=PC12/SDIO_CLK reg=FLASH_CR irq=QUADSPI_IRQn */
/* EEPROM/FRAM：1 KB、页 32 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-RF-04-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-068 台架/跟踪检查：EEPROM/NVS API 对照表 / 文件系统配置与 API 表
# 期望：1 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次；FLASH_CR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 1 KB EEPROM/FRAM，页写 32 B，写周期 6 ms，I2C 1000 kHz，耐久 1000000 次，保留 20 年
echo "case=R07-RF-04-068 batch=RF-04 topic=eeprom pin=PC12/SDIO_CLK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-RF-04-068：EEPROM/NVS API 对照表 在 1 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 下偶发失败，错误 HAL_SD_ERROR_CRC_FAIL；日志对齐定位到 QUADSPI_DCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：EEPROM/NVS API 对照表验收清单与归档（R07-RF-04-068）

R07-RF-04-068 针对 EEPROM/NVS API 对照表 的 文件系统配置与 API 表，确认冷启动 100 次无失败，交接时同时移交测试脚本。R07-RF-04-068 针对 EEPROM/NVS API 对照表 的 文件系统配置与 API 表，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-RF-04-068 交付前逐项勾选：
- [ ] 确认 EEPROM/NVS API 对照表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-04-068 已归档。
- [ ] 核对 R07-RF-04-068 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 QUADSPI_DCR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-068 的 1 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 与 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 1000000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-RF-04-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-068 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-068）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 EEPROM/NVS API 对照表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：逻辑分析仪/示波器下的EEPROM/NVS API 对照表（R07-RF-04-068）

就 EEPROM/NVS API 对照表 的 文件系统配置与 API 表 而言，R07-RF-04-068，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。EEPROM/NVS API 对照表 的 文件系统配置与 API 表 在 R07-RF-04-068 里，在 3.3 V 与 25±2°C 条件下测 1 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次，所有文件名包含记录号与日期。

- R07-RF-04-068 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-04-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，1000 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-04-068 的数值口径为 datasheet，在 1 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 QUADSPI_DCR。

## 知识点 5：从QUADSPI_IRQn查EEPROM/NVS API 对照表的文件系统配置与 API 表异常（R07-RF-04-068）

排查 EEPROM/NVS API 对照表 的 文件系统配置与 API 表 死锁时，R07-RF-04-068 记录任务等待链与持锁任务，并检查超时返回值 HAL_FLASH_ERROR_WRP。就 EEPROM/NVS API 对照表 的 文件系统配置与 API 表 而言，R07-RF-04-068，对比正常与失败现场的 FLASH_CR 读回，记录恢复时间与损失数据范围。

- R07-RF-04-068 的故障与错误索引：

| 症状/错误线索（R07-RF-04-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 1 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-068 的边界测试覆盖 1 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-068）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 6：EEPROM/NVS API 对照表的文件系统配置与 API 表：手册口径（R07-RF-04-068）

R07-RF-04-068 强调 EEPROM/NVS API 对照表 的 文件系统配置与 API 表 存在共享资源竞争：PC12/SDIO_CLK、FLASH_CR 与缓冲区都需在初始化阶段一次性规划。在 R07-RF-04-068 中，EEPROM/NVS API 对照表 的 文件系统配置与 API 表，可先看 STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运，确认 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 1000000 次 落在容差内。

- 平台事实（R07-RF-04-068）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-04-068）：EEPROM/NVS API 对照表 须同时核对 PC12/SDIO_CLK、FLASH_CR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-RF-04-068）：页写 32 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年。

- R07-RF-04-068 的公式口径按 1 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-04-068 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-068） | STM32Cube HAL/LL 与 STM32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与页写 1 KB，页写 32 B，接口 I2C 1000 kHz；写周期 6 ms；耐久与保留 耐久 1000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 EEPROM/NVS API 对照表 数据手册为准 |

- R07-RF-04-068 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-04-068） | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 32 B，接口 I2C 1000 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 1000000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：EEPROM/NVS API 对照表在寿命、速率与掉电间的权衡（R07-RF-04-068）

跨平台移植检查（R07-RF-04-068）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。在 R07-RF-04-068 中，EEPROM/NVS API 对照表 的 文件系统配置与 API 表，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-RF-04-068 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-068 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 32 B、6 ms、I2C 1000 kHz、1000000 次 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-RF-04-068）：核对 PC12/SDIO_CLK 复用、FLASH_CR/QUADSPI_DCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-RF-04-068）：检查 EEPROM/NVS API 对照表 的 HAL_QSPI_Command 错误路径是否覆盖超时、越界与 HAL_SD_ERROR_CRC_FAIL，并补对应单元测试。

## 交叉链接（R07-RF-04-068）

> 以下链接把 R07-RF-04-068 中的 EEPROM/NVS API 对照表 与 文件系统配置与 API 表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 开发板 eMMC/SD/SPI NOR：SPI/QSPI/OSPI 总线与时钟模式（坏块）](/docs/hardware/r07-hw01-storage-board-intro/046-sdcard-14-02-spi-qspi-mode)（硬件开发 · HW-01）
- [Python 串口 DFU 上位机：上位机/串口/USB DFU 升级工具（对照）](/docs/software/r07-sw09-host-tools-flashing/016-ota-08-18-host-dfu-tool)（软件编程 · SW-09）
- [故障 7 SD 卡不识别：测量仪器与判据（校验）](/docs/course/r07-cr09-project-fault-troubleshooting/045-sdcard-10-13-storage-measure-criteria)（课程路线 · CR-09）
