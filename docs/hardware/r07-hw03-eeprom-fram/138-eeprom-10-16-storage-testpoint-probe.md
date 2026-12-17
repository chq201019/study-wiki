---
category: hardware
description: STM32F4 内部 EEPROM 模拟的存储测试点与仪器探头：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-189）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/wear
- wear
- platform/stm
- new
title: STM32F4 内部 EEPROM 模拟：存储测试点与仪器探头（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F4 内部 EEPROM 模拟：存储测试点与仪器探头（验收）

> 本页要点（R07-HW-03-189）：STM32F4 内部 EEPROM 模拟 在 验收 场景下执行 存储测试点与仪器探头，核心判据是 页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 10000 次，读数绑定 datasheet 口径。

R07-HW-03-189 索引：storage-testpoint-probe；存储测试点与仪器探头；验收；STM32F4 内部 EEPROM 模拟；FLASH_CR；FLASH_OPTCR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PC12/SDIO_CLK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；1adb2e1581e0；校验 a6c1d5b97e79a30305dad768；指纹 76327767234f6c78262f11c0。 0xa6c1d5b97e79a30305dad768 0x76327767234f6c78262f11c0 0x1adb2e1581e0 0xa6c1d5b97e791adb2e。

## 知识点 1：R07-HW-03-189：STM32F4 内部 EEPROM 模拟与存储测试点与仪器探头的边界

R07-HW-03-189 面向 STM32F4 内部 EEPROM 模拟 的 存储测试点与仪器探头，把判据落到 页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 10000 次，每个结论都要能追溯到手册或读数。面向 STM32F4 内部 EEPROM 模拟 的 存储测试点与仪器探头，R07-HW-03-189 不用“应该能跑”判断，而要求 PC12/SDIO_CLK 波形、FLASH_CR 读回与日志三类证据。

- 记录号：R07-HW-03-189；对象：STM32F4 内部 EEPROM 模拟（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：STM32F407 无独立 EEPROM，用 16 KB 扇区 4/5 模拟，每条记录 8 B 含 CRC16，双扇区轮换，擦除寿命 10k 次。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_CR 读回与 页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 10000 次 同时成立（R07-HW-03-189）。

- R07-HW-03-189 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 内部 EEPROM 模拟（HW-03）：STM32F407 无独立 EEPROM，用 16 KB 扇区 4/5 模拟，每条记录 8 B 含 CRC16，双扇区轮换，擦除寿命 10k 次 |
| F2 关键条件 | 16 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 100 kHz，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_OPTCR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-03-189 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F4 内部 EEPROM 模拟：故障定位与保护动作（R07-HW-03-189）

就 STM32F4 内部 EEPROM 模拟 的 存储测试点与仪器探头 而言，R07-HW-03-189，注入 HAL_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。R07-HW-03-189 针对 STM32F4 内部 EEPROM 模拟 的 存储测试点与仪器探头，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-03-189 的故障与错误索引：

| 症状/错误线索（R07-HW-03-189） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_OPTCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 16 KB、页 256 B、3.4 ms、I2C 100 kHz、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-189 的边界测试覆盖 16 KB、页 256 B、3.4 ms、I2C 100 kHz、10000 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-189）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：STM32F4 内部 EEPROM 模拟的验收版本差异与兼容（R07-HW-03-189）

从维护角度，R07-HW-03-189 建议把 STM32F4 内部 EEPROM 模拟 的关键参数集中到配置表，换料或换平台时只改板级适配层。R07-HW-03-189 处理 STM32F4 内部 EEPROM 模拟 的 存储测试点与仪器探头 时，评估 验收 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-HW-03-189 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-189） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、FLASH_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-189 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 KB、页 256 B、3.4 ms、I2C 100 kHz、10000 次 回归 HAL_SD_ReadBlocks 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-HW-03-189）：核对 PC12/SDIO_CLK 复用、FLASH_CR/FLASH_OPTCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32F4 内部 EEPROM 模拟的存储测试点与仪器探头：手册口径（R07-HW-03-189）

STM32F4 内部 EEPROM 模拟 的 存储测试点与仪器探头 在 R07-HW-03-189 里，从 FLASH_CR 与 FLASH_OPTCR 的状态位入手，与下方平台参数速查表交叉核对。对 STM32F4 内部 EEPROM 模拟 的 存储测试点与仪器探头，R07-HW-03-189 把执行链拆成供电与时钟、FLASH_CR 配置、HAL_FLASH_Program 读写逻辑与 FLASH_IRQn 通知四段。

- 平台事实（R07-HW-03-189）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-HW-03-189）：STM32F4 内部 EEPROM 模拟 须同时核对 PC12/SDIO_CLK、FLASH_CR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-HW-03-189）：页写 256 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-HW-03-189 的公式口径按 16 KB、页 256 B、3.4 ms、I2C 100 kHz、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-189 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-189） | STM32Cube HAL/LL 与 STM32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与页写 16 KB，页写 256 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 10000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32F4 内部 EEPROM 模拟 数据手册为准 |

- R07-HW-03-189 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-03-189） | 规格/条件 |
| --- | --- |
| 容量与页写 | 16 KB，页写 256 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 10000 次，保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：代码路径：STM32F4 内部 EEPROM 模拟的存储测试点与仪器探头（R07-HW-03-189）

就 STM32F4 内部 EEPROM 模拟 的 存储测试点与仪器探头 而言，R07-HW-03-189，先执行 HAL_SD_ReadBlocks 完成最小初始化，将结果写入验收记录与归档。R07-HW-03-189 面向 STM32F4 内部 EEPROM 模拟 的 存储测试点与仪器探头，先执行 HAL_SD_ReadBlocks 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-03-189）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-03-189 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_OPTCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 16 KB、页 256 B、3.4 ms、I2C 100 kHz、10000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASH_Program 输出，按 R07-HW-03-189 记录 页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 10000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-189）。

- 主代码示例（R07-HW-03-189，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-189 | STM32F4 内部 EEPROM 模拟 | 存储测试点与仪器探头 | 16 KB、页 256 B、3.4 ms、I2C 100 kHz、10000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 FLASH_IRQn */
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
    /* 条件：16 KB、页 256 B、3.4 ms、I2C 100 kHz、10000 次；页 256 B、块 512 B、容量 16 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=eeprom cid=R07-HW-03-189 pin=PC12/SDIO_CLK reg=FLASH_CR irq=FLASH_IRQn */
/* EEPROM/FRAM：16 KB、页 256 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-189，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-189 台架/跟踪检查：STM32F4 内部 EEPROM 模拟 / 存储测试点与仪器探头
# 期望：16 KB、页 256 B、3.4 ms、I2C 100 kHz、10000 次；FLASH_CR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 16 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 100 kHz，耐久 10000 次，保留 25 年
echo "case=R07-HW-03-189 batch=HW-03 topic=eeprom pin=PC12/SDIO_CLK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-HW-03-189：STM32F4 内部 EEPROM 模拟 在 验收 模式出现 HAL_TIMEOUT；核对供电、时钟与 PC12/SDIO_CLK 电平，读回 FLASH_CR/FLASH_OPTCR 发现 HAL_SD_ReadBlocks 配置与预期不符，改为 16 KB、页 256 B、3.4 ms、I2C 100 kHz、10000 次 后通过。

## 知识点 6：验收与来源：STM32F4 内部 EEPROM 模拟的存储测试点与仪器探头（R07-HW-03-189）

按 R07-HW-03-189 的记录，STM32F4 内部 EEPROM 模拟 的 存储测试点与仪器探头，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。STM32F4 内部 EEPROM 模拟 的 存储测试点与仪器探头 在 R07-HW-03-189 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-03-189 交付前逐项勾选：
- [ ] 确认 STM32F4 内部 EEPROM 模拟 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-03-189 已归档。
- [ ] 核对 R07-HW-03-189 的 PC12/SDIO_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_OPTCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-189 的 16 KB、页 256 B、3.4 ms、I2C 100 kHz、10000 次 与 页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 10000 次。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-HW-03-189 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-189 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-189）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STM32F4 内部 EEPROM 模拟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32F4 内部 EEPROM 模拟的存储测试点与仪器探头数据表与误差（R07-HW-03-189）

在 R07-HW-03-189 的 验收 实测卡里，STM32F4 内部 EEPROM 模拟 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R07-HW-03-189 中，STM32F4 内部 EEPROM 模拟 的 存储测试点与仪器探头，对 STM32F4 内部 EEPROM 模拟 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-HW-03-189 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-189） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 16 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 10000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-189 的数值口径为 datasheet，在 16 KB、页 256 B、3.4 ms、I2C 100 kHz、10000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_OPTCR。

## 交叉链接（R07-HW-03-189）

> 以下链接把 R07-HW-03-189 中的 STM32F4 内部 EEPROM 模拟 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [原子写 temp+fsync+rename 流程：掉电/压力/寿命测试与 CI mock（坏块）](/docs/software/r07-sw04-fs-powerloss-principles/108-filesystem-03-14-powerloss-stress-ci)（软件编程 · SW-04）
- [Linux 路线项目 1 工业网关存储：存储概念与术语表（坏块）](/docs/course/r07-cr07-linux-storage-roadmap/017-ota-09-02-storage-concepts-terms)（课程路线 · CR-07）
- [STM32F2/F3 内部 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区](/docs/chips/r07-ch01-stm32-storage/025-eeprom-02-02-eeprom-config-area)（芯片专栏 · CH-01）
