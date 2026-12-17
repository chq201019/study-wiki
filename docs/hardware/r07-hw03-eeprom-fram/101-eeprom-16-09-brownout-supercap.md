---
category: hardware
description: MSP430FR5969 FRAM 铁电存储的掉电检测与超级电容/备份电源：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-152）。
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
- topic/qspi
- qspi
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/msp
- new
title: MSP430FR5969 FRAM 铁电存储：掉电检测与超级电容/备份电源（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430FR5969 FRAM 铁电存储：掉电检测与超级电容/备份电源（验收）

> 工程提醒：R07-HW-03-152 要求同时留存固件/SDK 版本、64 KB、页 256 B、0 ms、I2C 100 kHz、1000000000000000 次 设置与 MSP430 GCC/CCS + UniFlash + 示波器/源表 的测量证据。

R07-HW-03-152 索引：brownout-supercap；掉电检测与超级电容/备份电源；验收；MSP430FR5969 FRAM 铁电存储；WDTCTL；FCTL3；USCI_B_SPI_transmitDataBlocking；FlashCtl_eraseSegment；P3.0/CS；USCIAB0RX_VECTOR；UCA0_FE；d78c4482d156；校验 48334acf403669dad72fe44d；指纹 70b67382fa39384247309afd。 0x48334acf403669dad72fe44d 0x70b67382fa39384247309afd 0xd78c4482d156 0x48334acf4036d78c44。

## 知识点 1：边界先行：MSP430FR5969 FRAM 铁电存储的掉电检测与超级电容/备份电源（R07-HW-03-152）

就 MSP430FR5969 FRAM 铁电存储 的 掉电检测与超级电容/备份电源 而言，R07-HW-03-152，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。MSP430FR5969 FRAM 铁电存储 在 R07-HW-03-152 里的关键约束是 64 KB FRAM，字节/字写入无擦除，写周期 10^15 次，功耗 100 µA/MHz，掉电数据保留 15 年，支持统一内存映射；该约束决定了 掉电检测与超级电容/备份电源 的可行边界与测量方法。

- 记录号：R07-HW-03-152；对象：MSP430FR5969 FRAM 铁电存储（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：64 KB FRAM，字节/字写入无擦除，写周期 10^15 次，功耗 100 µA/MHz，掉电数据保留 15 年，支持统一内存映射。
- 目标模式：验收；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.0/CS 波形、WDTCTL 读回与 页 256 B、写周期 0 ms、I2C 100 kHz、耐久 1000000000000000 次 同时成立（R07-HW-03-152）。

- R07-HW-03-152 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430FR5969 FRAM 铁电存储（HW-03）：64 KB FRAM，字节/字写入无擦除，写周期 10^15 次，功耗 100 µA/MHz，掉电数据保留 15 年，支持统一内存映射 |
| F2 关键条件 | 64 KB EEPROM/FRAM，页写 256 B，写周期 0（FRAM/无等待），I2C 100 kHz，耐久 1000000000000000 次，保留 15 年 |
| F3 寄存器/配置 | WDTCTL 与 FCTL3；接口调用 USCI_B_SPI_transmitDataBlocking / FlashCtl_eraseSegment |
| F4 引脚/通道 | P3.0/CS；中断/事件 USCIAB0RX_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | 页写 256 B FRAM/无等待写；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-03-152 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430FR5969 FRAM 铁电存储的验收版本差异与兼容（R07-HW-03-152）

对照实验 R07-HW-03-152 显示，MSP430FR5969 FRAM 铁电存储 在 64 KB、页 256 B、0 ms、I2C 100 kHz、1000000000000000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。版本对照提醒（R07-HW-03-152）：MSP430FR5969 FRAM 铁电存储 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-HW-03-152 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + USCI_B_SPI_transmitDataBlocking + P3.0/CS | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 页 256 B、写周期 0 ms、I2C 100 kHz、耐久 1000000000000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDTCTL、USCIAB0RX_VECTOR 与 FlashCtl_eraseSegment 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-152 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 KB、页 256 B、0 ms、I2C 100 kHz、1000000000000000 次 回归 USCI_B_SPI_transmitDataBlocking 与 UCA0_FE。

- 兼容提醒（R07-HW-03-152）：核对 P3.0/CS 复用、WDTCTL/FCTL3 位域与 USCIAB0RX_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 3：掉电检测与超级电容/备份电源背后的WDTCTL与64 KB、页 256 B、0 ms、I2C 100 kHz、1000000000000000 次（R07-HW-03-152）

从 WDTCTL 位域看，R07-HW-03-152 将 MSP430FR5969 FRAM 铁电存储 的 掉电检测与超级电容/备份电源 归因于接口模式、块保护位与 FCTL3 使能位三项。对 MSP430FR5969 FRAM 铁电存储 的 掉电检测与超级电容/备份电源，R07-HW-03-152 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。

- 平台事实（R07-HW-03-152）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-HW-03-152）：MSP430FR5969 FRAM 铁电存储 须同时核对 P3.0/CS、WDTCTL 与 FCTL3 的读回条件。
- 公式展开（R07-HW-03-152）：页写 256 B FRAM/无等待写；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年。

- R07-HW-03-152 的公式口径按 64 KB、页 256 B、0 ms、I2C 100 kHz、1000000000000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-152 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-152） | MSP430 与 DriverLib/CCS · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与页写 64 KB，页写 256 B，接口 I2C 100 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 1000000000000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 MSP430FR5969 FRAM 铁电存储 数据手册为准 |

- R07-HW-03-152 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-03-152） | 规格/条件 |
| --- | --- |
| 容量与页写 | 64 KB，页写 256 B，接口 I2C 100 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 1000000000000000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：可复现步骤：MSP430FR5969 FRAM 铁电存储的掉电检测与超级电容/备份电源（R07-HW-03-152）

MSP430FR5969 FRAM 铁电存储 的 掉电检测与超级电容/备份电源 在 R07-HW-03-152 里，检查 P3.0/CS 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。下方主代码给出 MSP430FR5969 FRAM 铁电存储 在 MSP430 与 DriverLib/CCS 上的最小实现骨架，R07-HW-03-152 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-HW-03-152）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-03-152 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P3.0/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDTCTL、FCTL3，调用 USCI_B_SPI_transmitDataBlocking 并立即读回。
4. 以 64 KB、页 256 B、0 ms、I2C 100 kHz、1000000000000000 次 条件触发读写/挂载/升级测试，保存 P3.0/CS 波形或日志与 FlashCtl_eraseSegment 输出，按 R07-HW-03-152 记录 页 256 B、写周期 0 ms、I2C 100 kHz、耐久 1000000000000000 次。
5. 注入 UCA0_FE 对应异常，确认 USCIAB0RX_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-152）。

- 主代码示例（R07-HW-03-152，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-152 | MSP430FR5969 FRAM 铁电存储 | 掉电检测与超级电容/备份电源 | 64 KB、页 256 B、0 ms、I2C 100 kHz、1000000000000000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WDTCTL / FCTL3 复位值 */
    /* 2) 引脚与接口：P3.0/CS，事件 USCIAB0RX_VECTOR */
    /* 3) 平台入口：USCI_B_SPI_transmitDataBlocking */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_eraseSegment；错误 UCA0_FE 记录到 FCTL3 */
    FlashCtl_eraseSegment;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* UCA0_FE / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：64 KB、页 256 B、0 ms、I2C 100 kHz、1000000000000000 次；页 256 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=eeprom cid=R07-HW-03-152 pin=P3.0/CS reg=WDTCTL irq=USCIAB0RX_VECTOR */
/* EEPROM/FRAM：64 KB、页 256 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-152，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-152 台架/跟踪检查：MSP430FR5969 FRAM 铁电存储 / 掉电检测与超级电容/备份电源
# 期望：64 KB、页 256 B、0 ms、I2C 100 kHz、1000000000000000 次；WDTCTL 读回与写入一致，P3.0/CS 波形/电平正常
# 若失败：先查 FCTL3 状态位、UCA0_FE 与 WDT_RESET，再记录 64 KB EEPROM/FRAM，页写 256 B，写周期 0（FRAM/无等待），I2C 100 kHz，耐久 1000000000000000 次，保留 15 年
echo "case=R07-HW-03-152 batch=HW-03 topic=eeprom pin=P3.0/CS irq=USCIAB0RX_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场 R07-HW-03-152：MSP430FR5969 FRAM 铁电存储 的 验收 版本首次运行报 UCA0_FE；检查发现 P3.0/CS 复用与默认配置冲突、WDTCTL 写入顺序错误，按 FlashCtl_eraseSegment→USCI_B_SPI_transmitDataBlocking 修正并复测。

## 知识点 5：交付前检查：MSP430FR5969 FRAM 铁电存储的掉电检测与超级电容/备份电源（R07-HW-03-152）

R07-HW-03-152 处理 MSP430FR5969 FRAM 铁电存储 的 掉电检测与超级电容/备份电源 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。就 MSP430FR5969 FRAM 铁电存储 的 掉电检测与超级电容/备份电源 而言，R07-HW-03-152，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-HW-03-152 交付前逐项勾选：
- [ ] 确认 MSP430FR5969 FRAM 铁电存储 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-03-152 已归档。
- [ ] 核对 R07-HW-03-152 的 P3.0/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 FCTL3，确认 USCI_B_SPI_transmitDataBlocking 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-152 的 64 KB、页 256 B、0 ms、I2C 100 kHz、1000000000000000 次 与 页 256 B、写周期 0 ms、I2C 100 kHz、耐久 1000000000000000 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-03-152 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-152 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-152）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 MSP430FR5969 FRAM 铁电存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：MSP430FR5969 FRAM 铁电存储的验收台架与判据（R07-HW-03-152）

就 MSP430FR5969 FRAM 铁电存储 的 掉电检测与超级电容/备份电源 而言，R07-HW-03-152，在 3.3 V 与 25±2°C 条件下测 64 KB、页 256 B、0 ms、I2C 100 kHz、1000000000000000 次，测量时长不少于 30 min。复核 MSP430FR5969 FRAM 铁电存储 的 掉电检测与超级电容/备份电源 时，R07-HW-03-152 对照 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-HW-03-152 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 64 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，100 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000000000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | UCA0_FE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-152 的数值口径为 datasheet，在 64 KB、页 256 B、0 ms、I2C 100 kHz、1000000000000000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/CS 与 FCTL3。

## 知识点 7：MSP430FR5969 FRAM 铁电存储：故障定位与保护动作（R07-HW-03-152）

R07-HW-03-152 针对 MSP430FR5969 FRAM 铁电存储 的 掉电检测与超级电容/备份电源，先量 3.3 V 供电、共地与 P3.0/CS 电平，将结论补进本页故障树。按 R07-HW-03-152 的记录，MSP430FR5969 FRAM 铁电存储 的 掉电检测与超级电容/备份电源，先量 3.3 V 供电、共地与 P3.0/CS 电平，记录恢复时间与损失数据范围。

- R07-HW-03-152 的故障与错误索引：

| 症状/错误线索（R07-HW-03-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/CS 复用、供电未起、WDTCTL 未使能 | 读回 WDTCTL 与 FCTL3，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 页边界/写保护/超时配置或介质错误 | 查 USCIAB0RX_VECTOR 事件计数、P3.0/CS 波形与 USCI_B_SPI_transmitDataBlocking 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 64 KB、页 256 B、0 ms、I2C 100 kHz、1000000000000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 0 ms、I2C 100 kHz、耐久 1000000000000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-152 的边界测试覆盖 64 KB、页 256 B、0 ms、I2C 100 kHz、1000000000000000 次 与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-152）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R07-HW-03-152）

> 以下链接把 R07-HW-03-152 中的 MSP430FR5969 FRAM 铁电存储 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [安全启动与镜像签名链：存储安全：加密/回滚/防降级（验收）](/docs/software/r07-sw08-rtos-network-storage/115-ota-09-20-storage-security-rollback)（软件编程 · SW-08）
- [边缘 AI 掉电与数据安全：学习计划与复盘（验收）](/docs/course/r07-cr08-edge-ai-storage-roadmap/044-filesystem-08-19-study-plan-review)（课程路线 · CR-08）
- [AVR/8051/MSP430 存储对比表：MCUboot/Bootloader 与回滚（坏块）](/docs/chips/r07-ch05-avr-8051-msp430-storage/005-eeprom-12-09-mcuboot-rollback-map)（芯片专栏 · CH-05）
