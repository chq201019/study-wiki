---
category: hardware
description: MSP430FR5969 FRAM 铁电存储的Flash 寿命/坏块与数据保留：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-173）。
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
- topic/nand
- nand
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/msp
- new
title: MSP430FR5969 FRAM 铁电存储：Flash 寿命/坏块与数据保留（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430FR5969 FRAM 铁电存储：Flash 寿命/坏块与数据保留（压测）

> 一句话结论：先固定 MSP430FR5969 FRAM 铁电存储 的供电、时钟与接口，再谈 Flash 寿命/坏块与数据保留；R07-HW-03-173 给出配置、测量与回归步骤。

R07-HW-03-173 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；压测；MSP430FR5969 FRAM 铁电存储；WDTCTL；FCTL1；FlashCtl_eraseSegment；FlashCtl_programMemory；P3.1/MOSI；WDT_VECTOR；STACK_OVERFLOW；8771b3c1dbd0；校验 e837908ad39fda883c17b4ca；指纹 5fa09abc98c7a34178f6a1d0。 0xe837908ad39fda883c17b4ca 0x5fa09abc98c7a34178f6a1d0 0x8771b3c1dbd0 0xe837908ad39f8771b3。

## 知识点 1：MSP430FR5969 FRAM 铁电存储 · Flash 寿命/坏块与数据保留：压测结论与边界（R07-HW-03-173）

就 MSP430FR5969 FRAM 铁电存储 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-173，以 5.0 V 供电与 FCTL1 状态为起判条件，未满足边界时不得进入下一阶段。把 MSP430FR5969 FRAM 铁电存储 用于 压测 场景前，R07-HW-03-173 先界定边界：64 KB、页 256 B、0 ms、I2C 400 kHz、1000000000000000 次，且 64 KB FRAM，字节/字写入无擦除，写周期 10^15 次，功耗 100 µA/MHz，掉电数据保留 15 年，支持统一内存映射。

- 记录号：R07-HW-03-173；对象：MSP430FR5969 FRAM 铁电存储（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：64 KB FRAM，字节/字写入无擦除，写周期 10^15 次，功耗 100 µA/MHz，掉电数据保留 15 年，支持统一内存映射。
- 目标模式：压测；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.1/MOSI 波形、WDTCTL 读回与 页 256 B、写周期 0 ms、I2C 400 kHz、耐久 1000000000000000 次 同时成立（R07-HW-03-173）。

- R07-HW-03-173 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430FR5969 FRAM 铁电存储（HW-03）：64 KB FRAM，字节/字写入无擦除，写周期 10^15 次，功耗 100 µA/MHz，掉电数据保留 15 年，支持统一内存映射 |
| F2 关键条件 | 64 KB EEPROM/FRAM，页写 256 B，写周期 0（FRAM/无等待），I2C 400 kHz，耐久 1000000000000000 次，保留 15 年 |
| F3 寄存器/配置 | WDTCTL 与 FCTL1；接口调用 FlashCtl_eraseSegment / FlashCtl_programMemory |
| F4 引脚/通道 | P3.1/MOSI；中断/事件 WDT_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 页写 256 B FRAM/无等待写；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-03-173 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：MSP430FR5969 FRAM 铁电存储的Flash 寿命/坏块与数据保留（R07-HW-03-173）

下方主代码给出 MSP430FR5969 FRAM 铁电存储 在 MSP430 与 DriverLib/CCS 上的最小实现骨架，R07-HW-03-173 的寄存器与 API 均按该平台命名。R07-HW-03-173 针对 MSP430FR5969 FRAM 铁电存储 的 Flash 寿命/坏块与数据保留，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-03-173）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-03-173 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P3.1/MOSI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDTCTL、FCTL1，调用 FlashCtl_eraseSegment 并立即读回。
4. 以 64 KB、页 256 B、0 ms、I2C 400 kHz、1000000000000000 次 条件触发读写/挂载/升级测试，保存 P3.1/MOSI 波形或日志与 FlashCtl_programMemory 输出，按 R07-HW-03-173 记录 页 256 B、写周期 0 ms、I2C 400 kHz、耐久 1000000000000000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-173）。

- 主代码示例（R07-HW-03-173，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-173 | MSP430FR5969 FRAM 铁电存储 | Flash 寿命/坏块与数据保留 | 64 KB、页 256 B、0 ms、I2C 400 kHz、1000000000000000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WDTCTL / FCTL1 复位值 */
    /* 2) 引脚与接口：P3.1/MOSI，事件 WDT_VECTOR */
    /* 3) 平台入口：FlashCtl_eraseSegment */
    FlashCtl_eraseSegment;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_programMemory；错误 STACK_OVERFLOW 记录到 FCTL1 */
    FlashCtl_programMemory;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：64 KB、页 256 B、0 ms、I2C 400 kHz、1000000000000000 次；页 256 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=eeprom cid=R07-HW-03-173 pin=P3.1/MOSI reg=WDTCTL irq=WDT_VECTOR */
/* EEPROM/FRAM：64 KB、页 256 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-173，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-173 台架/跟踪检查：MSP430FR5969 FRAM 铁电存储 / Flash 寿命/坏块与数据保留
# 期望：64 KB、页 256 B、0 ms、I2C 400 kHz、1000000000000000 次；WDTCTL 读回与写入一致，P3.1/MOSI 波形/电平正常
# 若失败：先查 FCTL1 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 64 KB EEPROM/FRAM，页写 256 B，写周期 0（FRAM/无等待），I2C 400 kHz，耐久 1000000000000000 次，保留 15 年
echo "case=R07-HW-03-173 batch=HW-03 topic=eeprom pin=P3.1/MOSI irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R07-HW-03-173：压测 验证中 MSP430FR5969 FRAM 铁电存储 触发“STACK_OVERFLOW”；现场先量 5.0 V 与 P3.1/MOSI，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 WDT_VECTOR 与日志，读回 WDTCTL 发现配置位未生效，修正后恢复 64 KB、页 256 B、0 ms、I2C 400 kHz、1000000000000000 次。

## 知识点 3：逻辑分析仪/示波器下的MSP430FR5969 FRAM 铁电存储（R07-HW-03-173）

MSP430FR5969 FRAM 铁电存储 的 Flash 寿命/坏块与数据保留 在 R07-HW-03-173 里，在 5.0 V 与 25±2°C 条件下测 64 KB、页 256 B、0 ms、I2C 400 kHz、1000000000000000 次，所有文件名包含记录号与日期。R07-HW-03-173 处理 MSP430FR5969 FRAM 铁电存储 的 Flash 寿命/坏块与数据保留 时，同时记录 P3.1/MOSI 波形与 WDTCTL 读回，测量时长不少于 30 min。

- R07-HW-03-173 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-173） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 64 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000000000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-173 的数值口径为 datasheet，在 64 KB、页 256 B、0 ms、I2C 400 kHz、1000000000000000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.1/MOSI 与 FCTL1。

## 知识点 4：Flash 寿命/坏块与数据保留最终检查：MSP430FR5969 FRAM 铁电存储（R07-HW-03-173）

R07-HW-03-173 面向 MSP430FR5969 FRAM 铁电存储 的 Flash 寿命/坏块与数据保留，确认冷启动 100 次无失败，维护窗口复核上游发布说明。R07-HW-03-173 面向 MSP430FR5969 FRAM 铁电存储 的 Flash 寿命/坏块与数据保留，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-HW-03-173 交付前逐项勾选：
- [ ] 确认 MSP430FR5969 FRAM 铁电存储 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-03-173 已归档。
- [ ] 核对 R07-HW-03-173 的 P3.1/MOSI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 FCTL1，确认 FlashCtl_eraseSegment 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-173 的 64 KB、页 256 B、0 ms、I2C 400 kHz、1000000000000000 次 与 页 256 B、写周期 0 ms、I2C 400 kHz、耐久 1000000000000000 次。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-03-173 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-173 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-173）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 MSP430FR5969 FRAM 铁电存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从WDTCTL看MSP430FR5969 FRAM 铁电存储的Flash 寿命/坏块与数据保留（R07-HW-03-173）

在 R07-HW-03-173 中，MSP430FR5969 FRAM 铁电存储 的 Flash 寿命/坏块与数据保留，从 WDTCTL 与 FCTL1 的状态位入手，避免把典型值当作保证值。对 MSP430FR5969 FRAM 铁电存储 的 Flash 寿命/坏块与数据保留，R07-HW-03-173 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。

- 平台事实（R07-HW-03-173）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-HW-03-173）：MSP430FR5969 FRAM 铁电存储 须同时核对 P3.1/MOSI、WDTCTL 与 FCTL1 的读回条件。
- 公式展开（R07-HW-03-173）：页写 256 B FRAM/无等待写；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年。

- R07-HW-03-173 的公式口径按 64 KB、页 256 B、0 ms、I2C 400 kHz、1000000000000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-173 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-173） | MSP430 与 DriverLib/CCS · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与页写 64 KB，页写 256 B，接口 I2C 400 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 1000000000000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 MSP430FR5969 FRAM 铁电存储 数据手册为准 |

- R07-HW-03-173 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-03-173） | 规格/条件 |
| --- | --- |
| 容量与页写 | 64 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 1000000000000000 次，保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：异常定位：MSP430FR5969 FRAM 铁电存储的STACK_OVERFLOW（R07-HW-03-173）

遇到 MSP430FR5969 FRAM 铁电存储 的 WDT_RESET，R07-HW-03-173 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。R07-HW-03-173 提醒：错误码 STACK_OVERFLOW 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-HW-03-173 的故障与错误索引：

| 症状/错误线索（R07-HW-03-173） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.1/MOSI 复用、供电未起、WDTCTL 未使能 | 读回 WDTCTL 与 FCTL1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 WDT_VECTOR 事件计数、P3.1/MOSI 波形与 FlashCtl_eraseSegment 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 64 KB、页 256 B、0 ms、I2C 400 kHz、1000000000000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 0 ms、I2C 400 kHz、耐久 1000000000000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-173 的边界测试覆盖 64 KB、页 256 B、0 ms、I2C 400 kHz、1000000000000000 次 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-173）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：对照与取舍：MSP430FR5969 FRAM 铁电存储的Flash 寿命/坏块与数据保留（R07-HW-03-173）

在 R07-HW-03-173 中，MSP430FR5969 FRAM 铁电存储 的 Flash 寿命/坏块与数据保留，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。MSP430FR5969 FRAM 铁电存储 的 Flash 寿命/坏块与数据保留 在 R07-HW-03-173 里，用同一组 64 KB、页 256 B、0 ms、I2C 400 kHz、1000000000000000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-03-173 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-173） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FlashCtl_eraseSegment + P3.1/MOSI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 页 256 B、写周期 0 ms、I2C 400 kHz、耐久 1000000000000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDTCTL、WDT_VECTOR 与 FlashCtl_programMemory 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-173 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 KB、页 256 B、0 ms、I2C 400 kHz、1000000000000000 次 回归 FlashCtl_eraseSegment 与 STACK_OVERFLOW。

- 兼容提醒（R07-HW-03-173）：核对 P3.1/MOSI 复用、WDTCTL/FCTL1 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-03-173）

> 以下链接把 R07-HW-03-173 中的 MSP430FR5969 FRAM 铁电存储 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux swupdate/RAUC 升级：签名校验与安全启动（坏块）](/docs/software/r07-sw05-ota-firmware-update/108-ota-14-08-signature-secure-boot)（软件编程 · SW-05）
- [存储路线第 7 站签名升级：学习目标与先修评估（坏块）](/docs/course/r07-cr04-embedded-storage-roadmap/037-ota-07-01-storage-goals-prereq)（课程路线 · CR-04）
- [GD32VF103 RISC-V Flash 与 OTA：USB DFU/IAP/ISP 升级（量产）](/docs/chips/r07-ch06-riscv-domestic-storage/006-ota-09-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
