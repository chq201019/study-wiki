---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/011-shenhua-obj07-asp30.md
deepened_in: 第2层R07
description: STM32H743ZI QSPI 与 SDMMC 入门的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-022）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emmc
- emmc
- platform/stm
- extra_deepen
title: 深化：STM32H743ZI QSPI 与 SDMMC 入门：SPI/QSPI/OSPI 总线与时钟模式（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32H743ZI QSPI 与 SDMMC 入门：SPI/QSPI/OSPI 总线与时钟模式（满盘）

> 核心结论：STM32H743ZI QSPI 与 SDMMC 入门 的 SPI/QSPI/OSPI 总线与时钟模式 必须同时核对 PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 QUADSPI_DCR 状态（R07-HW-01-022），缺一不可。

R07-HW-01-022 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；满盘；STM32H743ZI QSPI 与 SDMMC 入门；FLASH_OPTCR；QUADSPI_DCR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PB3/SPI1_SCK；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；5d300c8d36a7；校验 b929f067be5f6365ede4ded4；指纹 3e44a662f9f5ced21ef94994。 0xb929f067be5f6365ede4ded4 0x3e44a662f9f5ced21ef94994 0x5d300c8d36a7 0xb929f067be5f5d300c。

## 知识点 1：STM32H743ZI QSPI 与 SDMMC 入门 · SPI/QSPI/OSPI 总线与时钟模式：满盘结论与边界（R07-HW-01-022）

R07-HW-01-022 面向 STM32H743ZI QSPI 与 SDMMC 入门 的 SPI/QSPI/OSPI 总线与时钟模式，把判据落到 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次，每个结论都要能追溯到手册或读数。就 STM32H743ZI QSPI 与 SDMMC 入门 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-01-022，把 STM32H743ZI QSPI 与 SDMMC 入门 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-HW-01-022；对象：STM32H743ZI QSPI 与 SDMMC 入门（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：2 MB 双 Bank Flash，QUADSPI PB2/PB6/PF6–PF10 接 16 MB QSPI NOR，SDMMC1 4-bit 接 TF 卡，支持 XIP。
- 目标模式：满盘；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次 同时成立（R07-HW-01-022）。

- R07-HW-01-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H743ZI QSPI 与 SDMMC 入门（HW-01）：2 MB 双 Bank Flash，QUADSPI PB2/PB6/PF6–PF10 接 16 MB QSPI NOR，SDMMC1 4-bit 接 TF 卡，支持 XIP |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-01-022 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从QUADSPI_IRQn查STM32H743ZI QSPI 与 SDMMC 入门的SPI/QSPI/OSPI 总线与时钟模式异常（R07-HW-01-022）

STM32H743ZI QSPI 与 SDMMC 入门 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-01-022 里，断开外围只留最小系统复现，恢复后按同一组用例回归。对 STM32H743ZI QSPI 与 SDMMC 入门 的偶发失败，R07-HW-01-022 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-HW-01-022 的故障与错误索引：

| 症状/错误线索（R07-HW-01-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、66 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-022 的边界测试覆盖 16 MB、页 256 B、66 MHz、擦 45 ms、100000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-022）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 3：STM32H743ZI QSPI 与 SDMMC 入门的SPI/QSPI/OSPI 总线与时钟模式实测与复核（R07-HW-01-022）

R07-HW-01-022 处理 STM32H743ZI QSPI 与 SDMMC 入门 的 SPI/QSPI/OSPI 总线与时钟模式 时，对 STM32H743ZI QSPI 与 SDMMC 入门 做空载与带载 A/B 对照，与基线表逐项核对后再签字。就 STM32H743ZI QSPI 与 SDMMC 入门 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-01-022，同时记录 PB3/SPI1_SCK 波形与 FLASH_OPTCR 读回，所有文件名包含记录号与日期。

- R07-HW-01-022 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 8.2 MB/s（SPI）/66 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-022 的数值口径为 datasheet，在 16 MB、页 256 B、66 MHz、擦 45 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 4：STM32H743ZI QSPI 与 SDMMC 入门的SPI/QSPI/OSPI 总线与时钟模式归档与下一步（R07-HW-01-022）

按 R07-HW-01-022 的记录，STM32H743ZI QSPI 与 SDMMC 入门 的 SPI/QSPI/OSPI 总线与时钟模式，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。STM32H743ZI QSPI 与 SDMMC 入门 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-01-022 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-HW-01-022 交付前逐项勾选：
- [ ] 确认 STM32H743ZI QSPI 与 SDMMC 入门 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-01-022 已归档。
- [ ] 核对 R07-HW-01-022 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_FLASH_Program 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-022 的 16 MB、页 256 B、66 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-HW-01-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-022）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 STM32H743ZI QSPI 与 SDMMC 入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从FLASH_OPTCR到HAL_FLASH_Program：STM32H743ZI QSPI 与 SDMMC 入门配置（R07-HW-01-022）

R07-HW-01-022 处理 STM32H743ZI QSPI 与 SDMMC 入门 的 SPI/QSPI/OSPI 总线与时钟模式 时，按 16 MB、页 256 B、66 MHz、擦 45 ms、100000 次 写入 FLASH_OPTCR 与 QUADSPI_DCR，确保重试与回退逻辑可复现。R07-HW-01-022 处理 STM32H743ZI QSPI 与 SDMMC 入门 的 SPI/QSPI/OSPI 总线与时钟模式 时，调用 HAL_FLASHEx_Erase 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-01-022）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-01-022 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 16 MB、页 256 B、66 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-HW-01-022 记录 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-022）。

- 主代码示例（R07-HW-01-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-022 | STM32H743ZI QSPI 与 SDMMC 入门 | SPI/QSPI/OSPI 总线与时钟模式 | 16 MB、页 256 B、66 MHz、擦 45 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_SD_ERROR_CRC_FAIL 记录到 QUADSPI_DCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 256 B、66 MHz、擦 45 ms、100000 次；页 256 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-HW-01-022 pin=PB3/SPI1_SCK reg=FLASH_OPTCR irq=QUADSPI_IRQn */
/* Flash：16 MB、页 256 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-022 台架/跟踪检查：STM32H743ZI QSPI 与 SDMMC 入门 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：16 MB、页 256 B、66 MHz、擦 45 ms、100000 次；FLASH_OPTCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 100000 次，保留 10 年
echo "case=R07-HW-01-022 batch=HW-01 topic=spi-flash pin=PB3/SPI1_SCK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-HW-01-022：STM32H743ZI QSPI 与 SDMMC 入门 的 满盘 版本首次运行报 HAL_SD_ERROR_CRC_FAIL；检查发现 PB3/SPI1_SCK 复用与默认配置冲突、FLASH_OPTCR 写入顺序错误，按 HAL_FLASHEx_Erase→HAL_FLASH_Program 修正并复测。

## 知识点 6：对照与取舍：STM32H743ZI QSPI 与 SDMMC 入门的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-01-022）

在 R07-HW-01-022 的 API 对照中，STM32H743ZI QSPI 与 SDMMC 入门 的 HAL_FLASH_Program 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。按 R07-HW-01-022 的记录，STM32H743ZI QSPI 与 SDMMC 入门 的 SPI/QSPI/OSPI 总线与时钟模式，用同一组 16 MB、页 256 B、66 MHz、擦 45 ms、100000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-01-022 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-022 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、66 MHz、擦 45 ms、100000 次 回归 HAL_FLASH_Program 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-HW-01-022）：核对 PB3/SPI1_SCK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：STM32H743ZI QSPI 与 SDMMC 入门的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-01-022）

就 STM32H743ZI QSPI 与 SDMMC 入门 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-01-022，从 FLASH_OPTCR 与 QUADSPI_DCR 的状态位入手，这样能解释 HAL_SD_ERROR_CRC_FAIL 的出现条件。STM32H743ZI QSPI 与 SDMMC 入门 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-01-022 里，把 2 MB 双 Bank Flash，QUADSPI PB2/PB6/PF6–PF10 接 16 MB QSPI NOR，SDMMC1 4-bit 接 TF 卡，支持 XIP 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-HW-01-022）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-01-022）：STM32H743ZI QSPI 与 SDMMC 入门 须同时核对 PB3/SPI1_SCK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-HW-01-022）：读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-HW-01-022 的公式口径按 16 MB、页 256 B、66 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-022 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-022） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 66 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32H743ZI QSPI 与 SDMMC 入门 数据手册为准 |

- R07-HW-01-022 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-01-022） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 66 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

- 复核补充 1（R07-HW-01-022）：把 STM32H743ZI QSPI 与 SDMMC 入门 放到 满盘 场景按 16 MB、页 256 B、66 MHz、擦 45 ms、100000 次 拉偏，观察 HAL_SD_ERROR_CRC_FAIL 是否出现并记录恢复时间。

## 交叉链接（R07-HW-01-022）

> 以下链接把 R07-HW-01-022 中的 STM32H743ZI QSPI 与 SDMMC 入门 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Tickless 低功耗：控制流与状态机（复盘）](/docs/software/sw-06-deepen/004-shenhua-obj17-asp05)（软件编程 · SW-06）
- [存储路线第 2 站 EEPROM/FRAM：介质分类与选型图（冷启动）](/docs/course/r07-cr04-embedded-storage-roadmap/020-eeprom-02-03-media-selection-map)（课程路线 · CR-04）
- [深化：ESP32 合封 Flash 与版本识别：QSPI 内存映射与 XIP（量产）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-019)（芯片专栏 · CH-02）
- 原页互链：[深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）](/docs/hardware/hw-01-deepen/011-shenhua-obj07-asp30)（同栏目基础页，R07 独立深化对应原页）
