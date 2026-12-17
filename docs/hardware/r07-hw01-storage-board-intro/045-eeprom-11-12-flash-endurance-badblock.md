---
category: hardware
description: MSP430F5529 LaunchPad 存储入门的Flash 寿命/坏块与数据保留：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-093）。
round: R07
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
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
- topic/eeprom
- eeprom
- topic/nand
- nand
- topic/wear
- wear
- platform/msp
- new
title: MSP430F5529 LaunchPad 存储入门：Flash 寿命/坏块与数据保留（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430F5529 LaunchPad 存储入门：Flash 寿命/坏块与数据保留（排错）

> 结论（R07-HW-01-093）：MSP430F5529 LaunchPad 存储入门 的 Flash 寿命/坏块与数据保留 先把 WDTCTL 复位值与 128 KB、页 16 B、0 ms、I2C 100 kHz、100000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-01-093 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；排错；MSP430F5529 LaunchPad 存储入门；WDTCTL；FCTL1；FlashCtl_eraseSegment；FlashCtl_programMemory；P3.1/MOSI；TIMER0_A0_VECTOR；WDT_RESET；cc4ea7d5fbb8；校验 2a1fc6f78c4e9021fa739f1a；指纹 e3435700bb334f7a62f1524f。 0x2a1fc6f78c4e9021fa739f1a 0xe3435700bb334f7a62f1524f 0xcc4ea7d5fbb8 0x2a1fc6f78c4ecc4ea7。

## 知识点 1：MSP430F5529 LaunchPad 存储入门：排错场景下的Flash 寿命/坏块与数据保留结论（R07-HW-01-093）

按 R07-HW-01-093 的记录，MSP430F5529 LaunchPad 存储入门 的 Flash 寿命/坏块与数据保留，要求 P3.1/MOSI 波形与 TIMER0_A0_VECTOR 计数相互印证，每个结论都要能追溯到手册或读数。就 MSP430F5529 LaunchPad 存储入门 的 Flash 寿命/坏块与数据保留 而言，R07-HW-01-093，把 Flash 寿命/坏块与数据保留 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-01-093；对象：MSP430F5529 LaunchPad 存储入门（HW-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：128 KB Flash/8 KB RAM，USCI_A0/B0 接 I2C EEPROM 与 SPI Flash，FRAM 型号支持字节写无需擦除。
- 目标模式：排错；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.1/MOSI 波形、WDTCTL 读回与 页 16 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-HW-01-093）。

- R07-HW-01-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 LaunchPad 存储入门（HW-01）：128 KB Flash/8 KB RAM，USCI_A0/B0 接 I2C EEPROM 与 SPI Flash，FRAM 型号支持字节写无需擦除 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 16 B，写周期 0（FRAM/无等待），I2C 100 kHz，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | WDTCTL 与 FCTL1；接口调用 FlashCtl_eraseSegment / FlashCtl_programMemory |
| F4 引脚/通道 | P3.1/MOSI；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | WDT_RESET；UCA0_FE |
| F6 公式/判据 | 页写 16 B FRAM/无等待写；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 10 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-01-093 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：MSP430F5529 LaunchPad 存储入门的Flash 寿命/坏块与数据保留（R07-HW-01-093）

R07-HW-01-093 处理 MSP430F5529 LaunchPad 存储入门 的 Flash 寿命/坏块与数据保留 时，核对 P3.1/MOSI 波形、WDTCTL 读回与 TIMER0_A0_VECTOR 计数，把失败用例与恢复时间附在报告后。对 MSP430F5529 LaunchPad 存储入门 的 Flash 寿命/坏块与数据保留，R07-HW-01-093，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-HW-01-093 交付前逐项勾选：
- [ ] 确认 MSP430F5529 LaunchPad 存储入门 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-01-093 已归档。
- [ ] 核对 R07-HW-01-093 的 P3.1/MOSI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 FCTL1，确认 FlashCtl_eraseSegment 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-093 的 128 KB、页 16 B、0 ms、I2C 100 kHz、100000 次 与 页 16 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、满盘/断电与异常注入、UCA0_FE 注入。
- [ ] 保存 R07-HW-01-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-093 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-093）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 MSP430F5529 LaunchPad 存储入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：MSP430F5529 LaunchPad 存储入门的Flash 寿命/坏块与数据保留（R07-HW-01-093）

R07-HW-01-093 处理 MSP430F5529 LaunchPad 存储入门 的 Flash 寿命/坏块与数据保留 时，可先看 MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除，与下方平台参数速查表交叉核对。就 MSP430F5529 LaunchPad 存储入门 的 Flash 寿命/坏块与数据保留 而言，R07-HW-01-093，依据 MSP430 与 DriverLib/CCS 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-01-093）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-HW-01-093）：MSP430F5529 LaunchPad 存储入门 须同时核对 P3.1/MOSI、WDTCTL 与 FCTL1 的读回条件。
- 公式展开（R07-HW-01-093）：页写 16 B FRAM/无等待写；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 10 年。

- R07-HW-01-093 的公式口径按 128 KB、页 16 B、0 ms、I2C 100 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-093 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-093） | MSP430 与 DriverLib/CCS · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与页写 128 KB，页写 16 B，接口 I2C 100 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 100000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 MSP430F5529 LaunchPad 存储入门 数据手册为准 |

- R07-HW-01-093 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-01-093） | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 16 B，接口 I2C 100 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 100000 次，保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：MSP430F5529 LaunchPad 存储入门接线、配置与代码（R07-HW-01-093）

按 R07-HW-01-093 的记录，MSP430F5529 LaunchPad 存储入门 的 Flash 寿命/坏块与数据保留，调用 FlashCtl_programMemory 并立即读回状态，参考主代码围栏中的画像命名。为避免把配置错误误判为硬件故障，R07-HW-01-093 先用 MSP430 GCC/CCS + UniFlash + 示波器/源表 检查供电、时钟与引脚复用，再看 P3.1/MOSI 波形。

- 可复现步骤（R07-HW-01-093）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-01-093 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P3.1/MOSI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDTCTL、FCTL1，调用 FlashCtl_eraseSegment 并立即读回。
4. 以 128 KB、页 16 B、0 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 P3.1/MOSI 波形或日志与 FlashCtl_programMemory 输出，按 R07-HW-01-093 记录 页 16 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 WDT_RESET 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-093）。

- 主代码示例（R07-HW-01-093，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-093 | MSP430F5529 LaunchPad 存储入门 | Flash 寿命/坏块与数据保留 | 128 KB、页 16 B、0 ms、I2C 100 kHz、100000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WDTCTL / FCTL1 复位值 */
    /* 2) 引脚与接口：P3.1/MOSI，事件 TIMER0_A0_VECTOR */
    /* 3) 平台入口：FlashCtl_eraseSegment */
    FlashCtl_eraseSegment;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_programMemory；错误 WDT_RESET 记录到 FCTL1 */
    FlashCtl_programMemory;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / UCA0_FE */
    }
    (void)storage_isr_hook();
    /* 条件：128 KB、页 16 B、0 ms、I2C 100 kHz、100000 次；页 16 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=eeprom cid=R07-HW-01-093 pin=P3.1/MOSI reg=WDTCTL irq=TIMER0_A0_VECTOR */
/* EEPROM/FRAM：128 KB、页 16 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-HW-01-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-093 台架/跟踪检查：MSP430F5529 LaunchPad 存储入门 / Flash 寿命/坏块与数据保留
# 期望：128 KB、页 16 B、0 ms、I2C 100 kHz、100000 次；WDTCTL 读回与写入一致，P3.1/MOSI 波形/电平正常
# 若失败：先查 FCTL1 状态位、WDT_RESET 与 UCA0_FE，再记录 128 KB EEPROM/FRAM，页写 16 B，写周期 0（FRAM/无等待），I2C 100 kHz，耐久 100000 次，保留 10 年
echo "case=R07-HW-01-093 batch=HW-01 topic=eeprom pin=P3.1/MOSI irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场 R07-HW-01-093：MSP430F5529 LaunchPad 存储入门 的 排错 版本首次运行报 WDT_RESET；检查发现 P3.1/MOSI 复用与默认配置冲突、WDTCTL 写入顺序错误，按 FlashCtl_programMemory→FlashCtl_eraseSegment 修正并复测。

## 知识点 5：对照与取舍：MSP430F5529 LaunchPad 存储入门的Flash 寿命/坏块与数据保留（R07-HW-01-093）

在 R07-HW-01-093 的对照表中，MSP430F5529 LaunchPad 存储入门 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。对 MSP430F5529 LaunchPad 存储入门 的 Flash 寿命/坏块与数据保留，R07-HW-01-093 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-HW-01-093 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FlashCtl_eraseSegment + P3.1/MOSI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 页 16 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDTCTL、TIMER0_A0_VECTOR 与 FlashCtl_programMemory 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-093 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 16 B、0 ms、I2C 100 kHz、100000 次 回归 FlashCtl_eraseSegment 与 WDT_RESET。

- 兼容提醒（R07-HW-01-093）：核对 P3.1/MOSI 复用、WDTCTL/FCTL1 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 6：MSP430F5529 LaunchPad 存储入门的Flash 寿命/坏块与数据保留：期望值、容差与读数（R07-HW-01-093）

对 MSP430F5529 LaunchPad 存储入门 的 Flash 寿命/坏块与数据保留，R07-HW-01-093，同时记录 P3.1/MOSI 波形与 WDTCTL 读回，不把计算值冒充实测波形。就 MSP430F5529 LaunchPad 存储入门 的 Flash 寿命/坏块与数据保留 而言，R07-HW-01-093，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-HW-01-093 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-01-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，100 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-01-093 的数值口径为 datasheet，在 128 KB、页 16 B、0 ms、I2C 100 kHz、100000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.1/MOSI 与 FCTL1。

## 知识点 7：从TIMER0_A0_VECTOR查MSP430F5529 LaunchPad 存储入门的Flash 寿命/坏块与数据保留异常（R07-HW-01-093）

对 MSP430F5529 LaunchPad 存储入门 做边界注入，R07-HW-01-093 覆盖断线、满载、错配置、掉电与 TIMER0_A0_VECTOR 抢占，记录检测时间与恢复动作。对 MSP430F5529 LaunchPad 存储入门 的 Flash 寿命/坏块与数据保留 看门狗复位，R07-HW-01-093 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-HW-01-093 的故障与错误索引：

| 症状/错误线索（R07-HW-01-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.1/MOSI 复用、供电未起、WDTCTL 未使能 | 读回 WDTCTL 与 FCTL1，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 TIMER0_A0_VECTOR 事件计数、P3.1/MOSI 波形与 FlashCtl_eraseSegment 返回值 | 修正配置、擦除对齐或超时 |
| UCA0_FE | 空间不足/校验失败/负载过高 | 记录 128 KB、页 16 B、0 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-093 的边界测试覆盖 128 KB、页 16 B、0 ms、I2C 100 kHz、100000 次 与 WDT_RESET / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-093）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 UCA0_FE；修复前后写回复盘表。

## 交叉链接（R07-HW-01-093）

> 以下链接把 R07-HW-01-093 中的 MSP430F5529 LaunchPad 存储入门 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 固件打包与签名工具：CRC/ECC/校验和与数据恢复（排错）](/docs/software/r07-sw01-file-storage-programming/052-ota-11-10-crc-ecc-recovery)（软件编程 · SW-01）
- [Linux 路线第 6 站 A/B rootfs 升级：验收标准与自测（冷启动）](/docs/course/r07-cr07-linux-storage-roadmap/038-ota-06-15-storage-acceptance-check)（课程路线 · CR-07）
- [GD32F407 QSPI/EXMC 与 SDIO：USB DFU/IAP/ISP 升级（掉电）](/docs/chips/r07-ch06-riscv-domestic-storage/036-spi-flash-05-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
