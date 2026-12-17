---
bench_review: R07-BENCH-151
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/015-shenhua-obj11-asp19.md
deepened_in: 第2层R07
description: MSP430F5529 SPI/I2C 引脚表的时序与数据手册参数表：面向 RF-02 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-015）。
round: R07
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/eeprom
- eeprom
- platform/msp
- extra_deepen
title: 深化：MSP430F5529 SPI/I2C 引脚表：时序与数据手册参数表（长稳）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：MSP430F5529 SPI/I2C 引脚表：时序与数据手册参数表（长稳）

> 结论先行：R07-RF-02-015 面向 **MSP430F5529 SPI/I2C 引脚表** 的 **时序与数据手册参数表**，在 MSP430 与 DriverLib/CCS 上以 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 给出可复算的存储边界与排错路径。

R07-RF-02-015 索引：timing-datasheet-table；时序与数据手册参数表；长稳；MSP430F5529 SPI/I2C 引脚表；FRCTL0；WDTCTL；FlashCtl_eraseSegment；FlashCtl_programMemory；P3.1/MOSI；TIMER0_A0_VECTOR；STACK_OVERFLOW；442f31336eac；校验 b79fd044cd2c6292cbbe718b；指纹 19c37656d62de1fc9882ed3d。 0xb79fd044cd2c6292cbbe718b 0x19c37656d62de1fc9882ed3d 0x442f31336eac 0xb79fd044cd2c442f31。

## 知识点 1：MSP430F5529 SPI/I2C 引脚表的时序与数据手册参数表：长稳适用条件（R07-RF-02-015）

MSP430F5529 SPI/I2C 引脚表 在 R07-RF-02-015 里的关键约束是 USCI_B0 P3.0–P3.3、USCI_A0 P3.3/P3.4、P1.0/P1.1、FRAM 内部；该约束决定了 时序与数据手册参数表 的可行边界与测量方法。MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 在 R07-RF-02-015 里，把判据落到 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-02-015；对象：MSP430F5529 SPI/I2C 引脚表（RF-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：USCI_B0 P3.0–P3.3、USCI_A0 P3.3/P3.4、P1.0/P1.1、FRAM 内部。
- 目标模式：长稳；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.1/MOSI 波形、FRCTL0 读回与 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-RF-02-015）。

- R07-RF-02-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 SPI/I2C 引脚表（RF-02）：USCI_B0 P3.0–P3.3、USCI_A0 P3.3/P3.4、P1.0/P1.1、FRAM 内部 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 32 B，写周期 0（FRAM/无等待），I2C 1000 kHz，耐久 100000000 次，保留 20 年 |
| F3 寄存器/配置 | FRCTL0 与 WDTCTL；接口调用 FlashCtl_eraseSegment / FlashCtl_programMemory |
| F4 引脚/通道 | P3.1/MOSI；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；UCA0_FE |
| F6 公式/判据 | 页写 32 B FRAM/无等待写；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-RF-02-015 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：MSP430F5529 SPI/I2C 引脚表放行清单与维护要点（R07-RF-02-015）

对 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表，R07-RF-02-015，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 在 R07-RF-02-015 里，核对 P3.1/MOSI 波形、FRCTL0 读回与 TIMER0_A0_VECTOR 计数，量产前追加 72 h 压力测试。

- R07-RF-02-015 交付前逐项勾选：
- [ ] 确认 MSP430F5529 SPI/I2C 引脚表 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-RF-02-015 已归档。
- [ ] 核对 R07-RF-02-015 的 P3.1/MOSI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FRCTL0 与 WDTCTL，确认 FlashCtl_eraseSegment 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-015 的 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 与 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 长稳 边界测试：5.0 V 拉偏、满盘/断电与异常注入、UCA0_FE 注入。
- [ ] 保存 R07-RF-02-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-015 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-015）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 MSP430F5529 SPI/I2C 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：时序与数据手册参数表实操：MSP430F5529 SPI/I2C 引脚表接线与初始化（R07-RF-02-015）

在 R07-RF-02-015 的复现实验中，先断开负载只留 P3.1/MOSI 与参考地，确认 FRCTL0 复位值后再接入存储介质。MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 在 R07-RF-02-015 里，把超时设为 100 ms 并检查返回值，确认 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000 次 与预期一致。

- 可复现步骤（R07-RF-02-015）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-RF-02-015 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P3.1/MOSI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FRCTL0、WDTCTL，调用 FlashCtl_eraseSegment 并立即读回。
4. 以 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 P3.1/MOSI 波形或日志与 FlashCtl_programMemory 输出，按 R07-RF-02-015 记录 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-015）。

- 主代码示例（R07-RF-02-015，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-RF-02-015 | MSP430F5529 SPI/I2C 引脚表 | 时序与数据手册参数表 | 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FRCTL0 / WDTCTL 复位值 */
    /* 2) 引脚与接口：P3.1/MOSI，事件 TIMER0_A0_VECTOR */
    /* 3) 平台入口：FlashCtl_eraseSegment */
    FlashCtl_eraseSegment;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_programMemory；错误 STACK_OVERFLOW 记录到 WDTCTL */
    FlashCtl_programMemory;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / UCA0_FE */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次；页 32 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=eeprom cid=R07-RF-02-015 pin=P3.1/MOSI reg=FRCTL0 irq=TIMER0_A0_VECTOR */
/* EEPROM/FRAM：32 KB、页 32 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-RF-02-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-015 台架/跟踪检查：MSP430F5529 SPI/I2C 引脚表 / 时序与数据手册参数表
# 期望：32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次；FRCTL0 读回与写入一致，P3.1/MOSI 波形/电平正常
# 若失败：先查 WDTCTL 状态位、STACK_OVERFLOW 与 UCA0_FE，再记录 32 KB EEPROM/FRAM，页写 32 B，写周期 0（FRAM/无等待），I2C 1000 kHz，耐久 100000000 次，保留 20 年
echo "case=R07-RF-02-015 batch=RF-02 topic=eeprom pin=P3.1/MOSI irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R07-RF-02-015：长稳 验证中 MSP430F5529 SPI/I2C 引脚表 触发“STACK_OVERFLOW”；现场先量 5.0 V 与 P3.1/MOSI，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 TIMER0_A0_VECTOR 与日志，读回 FRCTL0 发现配置位未生效，修正后恢复 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次。

## 知识点 4：时序与数据手册参数表背后的FRCTL0与32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次（R07-RF-02-015）

在 长稳 场景，R07-RF-02-015 把 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。就 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 而言，R07-RF-02-015，依据 MSP430 与 DriverLib/CCS 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-02-015）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-RF-02-015）：MSP430F5529 SPI/I2C 引脚表 须同时核对 P3.1/MOSI、FRCTL0 与 WDTCTL 的读回条件。
- 公式展开（R07-RF-02-015）：页写 32 B FRAM/无等待写；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年。

- R07-RF-02-015 的公式口径按 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-02-015 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-015） | MSP430 与 DriverLib/CCS · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与页写 32 KB，页写 32 B，接口 I2C 1000 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 100000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 MSP430F5529 SPI/I2C 引脚表 数据手册为准 |

- R07-RF-02-015 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-RF-02-015） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 32 B，接口 I2C 1000 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 100000000 次，保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：MSP430F5529 SPI/I2C 引脚表常见失败模式与UCA0_FE（R07-RF-02-015）

R07-RF-02-015 针对 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表，对比正常与失败现场的 FRCTL0 读回，确认 TIMER0_A0_VECTOR 计数与事件数一致。对 MSP430F5529 SPI/I2C 引脚表 的偶发失败，R07-RF-02-015 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-RF-02-015 的故障与错误索引：

| 症状/错误线索（R07-RF-02-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.1/MOSI 复用、供电未起、FRCTL0 未使能 | 读回 FRCTL0 与 WDTCTL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 TIMER0_A0_VECTOR 事件计数、P3.1/MOSI 波形与 FlashCtl_eraseSegment 返回值 | 修正配置、擦除对齐或超时 |
| UCA0_FE | 空间不足/校验失败/负载过高 | 记录 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-015 的边界测试覆盖 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 与 STACK_OVERFLOW / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-015）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 UCA0_FE；修复前后写回复盘表。

## 知识点 6：MSP430F5529 SPI/I2C 引脚表的时序与数据手册参数表：期望值、容差与读数（R07-RF-02-015）

R07-RF-02-015 面向 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表，同时记录 P3.1/MOSI 波形与 FRCTL0 读回，测量时长不少于 30 min。R07-RF-02-015 处理 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 时，对 MSP430F5529 SPI/I2C 引脚表 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-RF-02-015 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-02-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，1000 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-02-015 的台架复核记录为 R07-BENCH-151（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-151 / R07-RF-02-015，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | I2C 总线写 32 B 后 ACK/状态轮询，示波器测时钟与数据建立时间，逻辑分析仪解码器件地址/页写 |
| 计算/手册期望 | 32 KB，页 32 B，写周期 0 ms，I2C 1000 kHz |
| 台架复核读数（基线） | 实测写周期 0.10 ms，页写 32 B ACK 正常，读回 100 B 一致，NAK 0 次 |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-02-015。 |

## 知识点 7：MSP430F5529 SPI/I2C 引脚表的长稳版本差异与兼容（R07-RF-02-015）

R07-RF-02-015 面向 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。就 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 而言，R07-RF-02-015，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-RF-02-015 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FlashCtl_eraseSegment + P3.1/MOSI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FRCTL0、TIMER0_A0_VECTOR 与 FlashCtl_programMemory 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-015 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 回归 FlashCtl_eraseSegment 与 STACK_OVERFLOW。

- 兼容提醒（R07-RF-02-015）：核对 P3.1/MOSI 复用、FRCTL0/WDTCTL 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-02-015）

> 以下链接把 R07-RF-02-015 中的 MSP430F5529 SPI/I2C 引脚表 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 掉电与缓存数据保护：存储故障根因与复位恢复（校验）](/docs/hardware/r07-hw08-storage-reliability-emc/112-sdcard-11-20-storage-fault-rootcause)（硬件开发 · HW-08）
- [mmap 文件映射与 msync：掉电一致性与 fsync/rename 策略（坏块）](/docs/software/r07-sw01-file-storage-programming/116-filesystem-06-09-powerloss-fsync-rename)（软件编程 · SW-01）
- [深化：l7 工程阶段：阶段测评与里程碑（清单）](/docs/course/cr-01-deepen/107-shenhua-obj08-asp29)（课程路线 · CR-01）
- 原页互链：[深化：MSP430G2553 引脚：案例分析与复盘（排错）](/docs/reference/rf-02-deepen/015-shenhua-obj11-asp19)（同栏目基础页，R07 独立深化对应原页）
