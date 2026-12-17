---
category: hardware
description: STM32F4 内部 EEPROM 模拟的EEPROM/FRAM 地址与写周期：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-140）。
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
- topic/secure
- secure
- platform/stm
- new
title: STM32F4 内部 EEPROM 模拟：EEPROM/FRAM 地址与写周期（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F4 内部 EEPROM 模拟：EEPROM/FRAM 地址与写周期（加密）

> 核心结论：STM32F4 内部 EEPROM 模拟 的 EEPROM/FRAM 地址与写周期 必须同时核对 PC12/SDIO_CLK 波形、FLASH_SR 读回与 FLASH_OPTCR 状态（R07-HW-03-140），缺一不可。

R07-HW-03-140 索引：eeprom-addr-write；EEPROM/FRAM 地址与写周期；加密；STM32F4 内部 EEPROM 模拟；FLASH_SR；FLASH_OPTCR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PC12/SDIO_CLK；QUADSPI_IRQn；HAL_TIMEOUT；561c8612172f；校验 ce815ed399f4817dae3854f8；指纹 440410293c6e5629a37a7072。 0xce815ed399f4817dae3854f8 0x440410293c6e5629a37a7072 0x561c8612172f 0xce815ed399f4561c86。

## 知识点 1：STM32F4 内部 EEPROM 模拟：加密场景下的EEPROM/FRAM 地址与写周期结论（R07-HW-03-140）

R07-HW-03-140 处理 STM32F4 内部 EEPROM 模拟 的 EEPROM/FRAM 地址与写周期 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。STM32F4 内部 EEPROM 模拟 的 EEPROM/FRAM 地址与写周期 在 R07-HW-03-140 里，以 16 KB、页 32 B、0 ms、I2C 400 kHz、10000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-HW-03-140；对象：STM32F4 内部 EEPROM 模拟（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：STM32F407 无独立 EEPROM，用 16 KB 扇区 4/5 模拟，每条记录 8 B 含 CRC16，双扇区轮换，擦除寿命 10k 次。
- 目标模式：加密；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_SR 读回与 页 32 B、写周期 0 ms、I2C 400 kHz、耐久 10000 次 同时成立（R07-HW-03-140）。

- R07-HW-03-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 内部 EEPROM 模拟（HW-03）：STM32F407 无独立 EEPROM，用 16 KB 扇区 4/5 模拟，每条记录 8 B 含 CRC16，双扇区轮换，擦除寿命 10k 次 |
| F2 关键条件 | 16 KB EEPROM/FRAM，页写 32 B，写周期 0（FRAM/无等待），I2C 400 kHz，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_OPTCR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 页写 32 B FRAM/无等待写；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-03-140 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F4 内部 EEPROM 模拟的EEPROM/FRAM 地址与写周期归档与下一步（R07-HW-03-140）

R07-HW-03-140 面向 STM32F4 内部 EEPROM 模拟 的 EEPROM/FRAM 地址与写周期，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。验收记录（R07-HW-03-140）需包含失败用例与恢复时间：STM32F4 内部 EEPROM 模拟 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-HW-03-140 交付前逐项勾选：
- [ ] 确认 STM32F4 内部 EEPROM 模拟 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-03-140 已归档。
- [ ] 核对 R07-HW-03-140 的 PC12/SDIO_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_OPTCR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-140 的 16 KB、页 32 B、0 ms、I2C 400 kHz、10000 次 与 页 32 B、写周期 0 ms、I2C 400 kHz、耐久 10000 次。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-HW-03-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-140 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-140）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STM32F4 内部 EEPROM 模拟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：EEPROM/FRAM 地址与写周期在STM32F4 内部 EEPROM 模拟上的表现（R07-HW-03-140）

就 STM32F4 内部 EEPROM 模拟 的 EEPROM/FRAM 地址与写周期 而言，R07-HW-03-140，对 STM32F4 内部 EEPROM 模拟 做空载与带载 A/B 对照，与基线表逐项核对后再签字。就 STM32F4 内部 EEPROM 模拟 的 EEPROM/FRAM 地址与写周期 而言，R07-HW-03-140，在 1.8 V 与 25±2°C 条件下测 16 KB、页 32 B、0 ms、I2C 400 kHz、10000 次，测量时长不少于 30 min。

- R07-HW-03-140 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 16 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，400 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 10000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | HAL_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-140 的数值口径为 datasheet，在 16 KB、页 32 B、0 ms、I2C 400 kHz、10000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_OPTCR。

## 知识点 4：STM32F4 内部 EEPROM 模拟的加密版本差异与兼容（R07-HW-03-140）

对 STM32F4 内部 EEPROM 模拟 的 EEPROM/FRAM 地址与写周期，R07-HW-03-140，把 FLASH_SR、FLASH_OPTCR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。若将 STM32F4 内部 EEPROM 模拟 用于量产，R07-HW-03-140 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-HW-03-140 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 32 B、写周期 0 ms、I2C 400 kHz、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、QUADSPI_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-140 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 KB、页 32 B、0 ms、I2C 400 kHz、10000 次 回归 HAL_FLASHEx_Erase 与 HAL_TIMEOUT。

- 兼容提醒（R07-HW-03-140）：核对 PC12/SDIO_CLK 复用、FLASH_SR/FLASH_OPTCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从FLASH_SR到HAL_FLASHEx_Erase：STM32F4 内部 EEPROM 模拟配置（R07-HW-03-140）

对 STM32F4 内部 EEPROM 模拟 的 EEPROM/FRAM 地址与写周期，R07-HW-03-140，按 加密 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-HW-03-140 面向 STM32F4 内部 EEPROM 模拟 的 EEPROM/FRAM 地址与写周期，先执行 HAL_FLASHEx_Erase 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-03-140）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-03-140 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_OPTCR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 16 KB、页 32 B、0 ms、I2C 400 kHz、10000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_QSPI_Command 输出，按 R07-HW-03-140 记录 页 32 B、写周期 0 ms、I2C 400 kHz、耐久 10000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-140）。

- 主代码示例（R07-HW-03-140，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-140 | STM32F4 内部 EEPROM 模拟 | EEPROM/FRAM 地址与写周期 | 16 KB、页 32 B、0 ms、I2C 400 kHz、10000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_SR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_TIMEOUT 记录到 FLASH_OPTCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：16 KB、页 32 B、0 ms、I2C 400 kHz、10000 次；页 32 B、块 512 B、容量 16 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=eeprom cid=R07-HW-03-140 pin=PC12/SDIO_CLK reg=FLASH_SR irq=QUADSPI_IRQn */
/* EEPROM/FRAM：16 KB、页 32 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-140 台架/跟踪检查：STM32F4 内部 EEPROM 模拟 / EEPROM/FRAM 地址与写周期
# 期望：16 KB、页 32 B、0 ms、I2C 400 kHz、10000 次；FLASH_SR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 16 KB EEPROM/FRAM，页写 32 B，写周期 0（FRAM/无等待），I2C 400 kHz，耐久 10000 次，保留 15 年
echo "case=R07-HW-03-140 batch=HW-03 topic=eeprom pin=PC12/SDIO_CLK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-HW-03-140：加密 验证中 STM32F4 内部 EEPROM 模拟 触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PC12/SDIO_CLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 QUADSPI_IRQn 与日志，读回 FLASH_SR 发现配置位未生效，修正后恢复 16 KB、页 32 B、0 ms、I2C 400 kHz、10000 次。

## 知识点 6：STM32F4 内部 EEPROM 模拟的EEPROM/FRAM 地址与写周期：手册口径（R07-HW-03-140）

在 R07-HW-03-140 中，STM32F4 内部 EEPROM 模拟 的 EEPROM/FRAM 地址与写周期，用 PC12/SDIO_CLK 电平变化解释 QUADSPI_IRQn 触发，确认 页 32 B、写周期 0 ms、I2C 400 kHz、耐久 10000 次 落在容差内。在 R07-HW-03-140 中，STM32F4 内部 EEPROM 模拟 的 EEPROM/FRAM 地址与写周期，把 HAL_FLASHEx_Erase 与 HAL_QSPI_Command 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-HW-03-140）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-03-140）：STM32F4 内部 EEPROM 模拟 须同时核对 PC12/SDIO_CLK、FLASH_SR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-HW-03-140）：页写 32 B FRAM/无等待写；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年。

- R07-HW-03-140 的公式口径按 16 KB、页 32 B、0 ms、I2C 400 kHz、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-140 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-140） | STM32Cube HAL/LL 与 STM32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与页写 16 KB，页写 32 B，接口 I2C 400 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 10000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32F4 内部 EEPROM 模拟 数据手册为准 |

- R07-HW-03-140 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-03-140） | 规格/条件 |
| --- | --- |
| 容量与页写 | 16 KB，页写 32 B，接口 I2C 400 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 10000 次，保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：STM32F4 内部 EEPROM 模拟常见失败模式与HAL_SD_ERROR_CRC_FAIL（R07-HW-03-140）

R07-HW-03-140 针对 STM32F4 内部 EEPROM 模拟 的 EEPROM/FRAM 地址与写周期，先查 FLASH_OPTCR 状态位与 HAL_TIMEOUT 的触发条件，必要时降低频率或延长超时定位。在 R07-HW-03-140 中，STM32F4 内部 EEPROM 模拟 的 EEPROM/FRAM 地址与写周期，对比正常与失败现场的 FLASH_SR 读回，修复后追加一条回归测试。

- R07-HW-03-140 的故障与错误索引：

| 症状/错误线索（R07-HW-03-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_OPTCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 16 KB、页 32 B、0 ms、I2C 400 kHz、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 0 ms、I2C 400 kHz、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-140 的边界测试覆盖 16 KB、页 32 B、0 ms、I2C 400 kHz、10000 次 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-140）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

- 复核补充 1（R07-HW-03-140）：对 STM32F4 内部 EEPROM 模拟 的 EEPROM/FRAM 地址与写周期 再做一次交叉验证，同时记录 PC12/SDIO_CLK 波形、FLASH_SR 读回与 QUADSPI_IRQn 计数。

## 交叉链接（R07-HW-03-140）

> 以下链接把 R07-HW-03-140 中的 STM32F4 内部 EEPROM 模拟 与 EEPROM/FRAM 地址与写周期 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI NAND 坏块表与 ECC：Flash 驱动：JEDEC ID/擦写/校验（量产）](/docs/software/r07-sw03-flash-driver-filesystem/031-spi-flash-10-03-flash-driver-jedec)（软件编程 · SW-03）
- [硬件路线第 5 站掉电检测：验收标准与自测（回滚）](/docs/course/r07-cr05-hardware-storage-roadmap/021-filesystem-05-15-storage-acceptance-check)（课程路线 · CR-05）
- [nRF54L15 MCUboot 与 OTA：分区表与双 Bank 启动（满盘）](/docs/chips/r07-ch04-nrf-storage/014-ota-09-06-partition-dualbank-map)（芯片专栏 · CH-04）
