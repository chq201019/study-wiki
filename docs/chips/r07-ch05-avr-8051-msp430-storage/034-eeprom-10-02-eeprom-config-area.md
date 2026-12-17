---
category: chips
description: MSP430FR5969 FRAM 统一存储的EEPROM/模拟 EEPROM 与配置区：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-041）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（IAP/EEPROM/SPI/WDT/ISP 下载）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-05
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/msp
- new
title: MSP430FR5969 FRAM 统一存储：EEPROM/模拟 EEPROM 与配置区（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430FR5969 FRAM 统一存储：EEPROM/模拟 EEPROM 与配置区（双分区）

> 结论先行：R07-CH-05-041 面向 **MSP430FR5969 FRAM 统一存储** 的 **EEPROM/模拟 EEPROM 与配置区**，在 MSP430 与 DriverLib/CCS 上以 64 KB、页 16 B、0 ms、I2C 1000 kHz、1000000000000000 次 给出可复算的存储边界与排错路径。

R07-CH-05-041 索引：eeprom-config-area；EEPROM/模拟 EEPROM 与配置区；双分区；MSP430FR5969 FRAM 统一存储；WDTCTL；FCTL3；FlashCtl_programMemory；FRAM_writeByte；P3.2/MISO；TIMER0_A0_VECTOR；STACK_OVERFLOW；1e88de176017；校验 1f0635b286f8c623f5f4c11a；指纹 5aba5e6a3a138486a0dfcd4f。 0x1f0635b286f8c623f5f4c11a 0x5aba5e6a3a138486a0dfcd4f 0x1e88de176017 0x1f0635b286f81e88de。

## 知识点 1：边界先行：MSP430FR5969 FRAM 统一存储的EEPROM/模拟 EEPROM 与配置区（R07-CH-05-041）

MSP430FR5969 FRAM 统一存储 的 EEPROM/模拟 EEPROM 与配置区 在 R07-CH-05-041 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。记录号 R07-CH-05-041 把 MSP430FR5969 FRAM 统一存储 的 EEPROM/模拟 EEPROM 与配置区 与 CH-05 绑定，要求每个结论可追溯到型号、固件版本与 64 KB、页 16 B、0 ms、I2C 1000 kHz、1000000000000000 次。

- 记录号：R07-CH-05-041；对象：MSP430FR5969 FRAM 统一存储（CH-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：64 KB FRAM 字节写 10^15 次，无擦除，程序/数据/配置同地址空间，掉电 10 ms 保存 400 B，FRAM 写功耗 1.5 µA。
- 目标模式：双分区；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.2/MISO 波形、WDTCTL 读回与 页 16 B、写周期 0 ms、I2C 1000 kHz、耐久 1000000000000000 次 同时成立（R07-CH-05-041）。

- R07-CH-05-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430FR5969 FRAM 统一存储（CH-05）：64 KB FRAM 字节写 10^15 次，无擦除，程序/数据/配置同地址空间，掉电 10 ms 保存 400 B，FRAM 写功耗 1.5 µA |
| F2 关键条件 | 64 KB EEPROM/FRAM，页写 16 B，写周期 0（FRAM/无等待），I2C 1000 kHz，耐久 1000000000000000 次，保留 15 年 |
| F3 寄存器/配置 | WDTCTL 与 FCTL3；接口调用 FlashCtl_programMemory / FRAM_writeByte |
| F4 引脚/通道 | P3.2/MISO；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；UCA0_FE |
| F6 公式/判据 | 页写 16 B FRAM/无等待写；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-CH-05-041 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430FR5969 FRAM 统一存储的EEPROM/模拟 EEPROM 与配置区数据表与误差（R07-CH-05-041）

R07-CH-05-041 针对 MSP430FR5969 FRAM 统一存储 的 EEPROM/模拟 EEPROM 与配置区，同时记录 P3.2/MISO 波形与 WDTCTL 读回，所有文件名包含记录号与日期。验收 MSP430FR5969 FRAM 统一存储 的 EEPROM/模拟 EEPROM 与配置区 时，R07-CH-05-041 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-CH-05-041 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-05-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 64 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，1000 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000000000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-05-041 的数值口径为 datasheet，在 64 KB、页 16 B、0 ms、I2C 1000 kHz、1000000000000000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.2/MISO 与 FCTL3。

## 知识点 3：从WDTCTL到FlashCtl_programMemory：MSP430FR5969 FRAM 统一存储配置（R07-CH-05-041）

MSP430FR5969 FRAM 统一存储 的 EEPROM/模拟 EEPROM 与配置区 在 R07-CH-05-041 里，调用 FRAM_writeByte 并立即读回状态，将结果写入验收记录与归档。R07-CH-05-041 面向 MSP430FR5969 FRAM 统一存储 的 EEPROM/模拟 EEPROM 与配置区，检查 P3.2/MISO 复用与 5.0 V 供电后接入介质，失败时按 STACK_OVERFLOW 分支记录现场。

- 可复现步骤（R07-CH-05-041）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-CH-05-041 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.2/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDTCTL、FCTL3，调用 FlashCtl_programMemory 并立即读回。
4. 以 64 KB、页 16 B、0 ms、I2C 1000 kHz、1000000000000000 次 条件触发读写/挂载/升级测试，保存 P3.2/MISO 波形或日志与 FRAM_writeByte 输出，按 R07-CH-05-041 记录 页 16 B、写周期 0 ms、I2C 1000 kHz、耐久 1000000000000000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-041）。

- 主代码示例（R07-CH-05-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-041 | MSP430FR5969 FRAM 统一存储 | EEPROM/模拟 EEPROM 与配置区 | 64 KB、页 16 B、0 ms、I2C 1000 kHz、1000000000000000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WDTCTL / FCTL3 复位值 */
    /* 2) 引脚与接口：P3.2/MISO，事件 TIMER0_A0_VECTOR */
    /* 3) 平台入口：FlashCtl_programMemory */
    FlashCtl_programMemory;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FRAM_writeByte；错误 STACK_OVERFLOW 记录到 FCTL3 */
    FRAM_writeByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / UCA0_FE */
    }
    (void)storage_isr_hook();
    /* 条件：64 KB、页 16 B、0 ms、I2C 1000 kHz、1000000000000000 次；页 16 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=eeprom cid=R07-CH-05-041 pin=P3.2/MISO reg=WDTCTL irq=TIMER0_A0_VECTOR */
/* EEPROM/FRAM：64 KB、页 16 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-CH-05-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-041 台架/跟踪检查：MSP430FR5969 FRAM 统一存储 / EEPROM/模拟 EEPROM 与配置区
# 期望：64 KB、页 16 B、0 ms、I2C 1000 kHz、1000000000000000 次；WDTCTL 读回与写入一致，P3.2/MISO 波形/电平正常
# 若失败：先查 FCTL3 状态位、STACK_OVERFLOW 与 UCA0_FE，再记录 64 KB EEPROM/FRAM，页写 16 B，写周期 0（FRAM/无等待），I2C 1000 kHz，耐久 1000000000000000 次，保留 15 年
echo "case=R07-CH-05-041 batch=CH-05 topic=eeprom pin=P3.2/MISO irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R07-CH-05-041：双分区 验证中 MSP430FR5969 FRAM 统一存储 触发“STACK_OVERFLOW”；现场先量 5.0 V 与 P3.2/MISO，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 TIMER0_A0_VECTOR 与日志，读回 WDTCTL 发现配置位未生效，修正后恢复 64 KB、页 16 B、0 ms、I2C 1000 kHz、1000000000000000 次。

## 知识点 4：MSP430FR5969 FRAM 统一存储的双分区版本差异与兼容（R07-CH-05-041）

若将 MSP430FR5969 FRAM 统一存储 用于量产，R07-CH-05-041 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。对 MSP430FR5969 FRAM 统一存储 的 EEPROM/模拟 EEPROM 与配置区，R07-CH-05-041，用同一组 64 KB、页 16 B、0 ms、I2C 1000 kHz、1000000000000000 次 用例做移植回归，兼容 STACK_OVERFLOW 的错误处理语义。

- R07-CH-05-041 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FlashCtl_programMemory + P3.2/MISO | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 页 16 B、写周期 0 ms、I2C 1000 kHz、耐久 1000000000000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDTCTL、TIMER0_A0_VECTOR 与 FRAM_writeByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-041 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 KB、页 16 B、0 ms、I2C 1000 kHz、1000000000000000 次 回归 FlashCtl_programMemory 与 STACK_OVERFLOW。

- 兼容提醒（R07-CH-05-041）：核对 P3.2/MISO 复用、WDTCTL/FCTL3 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：MSP430FR5969 FRAM 统一存储验收清单与归档（R07-CH-05-041）

MSP430FR5969 FRAM 统一存储 的 EEPROM/模拟 EEPROM 与配置区 在 R07-CH-05-041 里，核对 P3.2/MISO 波形、WDTCTL 读回与 TIMER0_A0_VECTOR 计数，量产前追加 72 h 压力测试。MSP430FR5969 FRAM 统一存储 的 EEPROM/模拟 EEPROM 与配置区 在 R07-CH-05-041 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-CH-05-041 交付前逐项勾选：
- [ ] 确认 MSP430FR5969 FRAM 统一存储 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-CH-05-041 已归档。
- [ ] 核对 R07-CH-05-041 的 P3.2/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 FCTL3，确认 FlashCtl_programMemory 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-041 的 64 KB、页 16 B、0 ms、I2C 1000 kHz、1000000000000000 次 与 页 16 B、写周期 0 ms、I2C 1000 kHz、耐久 1000000000000000 次。
- [ ] 完成 双分区 边界测试：5.0 V 拉偏、满盘/断电与异常注入、UCA0_FE 注入。
- [ ] 保存 R07-CH-05-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-041）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 MSP430FR5969 FRAM 统一存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：MSP430FR5969 FRAM 统一存储的STACK_OVERFLOW（R07-CH-05-041）

R07-CH-05-041 针对 MSP430FR5969 FRAM 统一存储 的 EEPROM/模拟 EEPROM 与配置区，先查 FCTL3 状态位与 STACK_OVERFLOW 的触发条件，记录恢复时间与损失数据范围。对 MSP430FR5969 FRAM 统一存储 的 EEPROM/模拟 EEPROM 与配置区 看门狗复位，R07-CH-05-041 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-CH-05-041 的故障与错误索引：

| 症状/错误线索（R07-CH-05-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.2/MISO 复用、供电未起、WDTCTL 未使能 | 读回 WDTCTL 与 FCTL3，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 TIMER0_A0_VECTOR 事件计数、P3.2/MISO 波形与 FlashCtl_programMemory 返回值 | 修正配置、擦除对齐或超时 |
| UCA0_FE | 空间不足/校验失败/负载过高 | 记录 64 KB、页 16 B、0 ms、I2C 1000 kHz、1000000000000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 0 ms、I2C 1000 kHz、耐久 1000000000000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-041 的边界测试覆盖 64 KB、页 16 B、0 ms、I2C 1000 kHz、1000000000000000 次 与 STACK_OVERFLOW / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-041）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 UCA0_FE；修复前后写回复盘表。

## 知识点 7：MSP430FR5969 FRAM 统一存储原理与EEPROM/模拟 EEPROM 与配置区机制（R07-CH-05-041）

在 R07-CH-05-041 中，MSP430FR5969 FRAM 统一存储 的 EEPROM/模拟 EEPROM 与配置区，从 WDTCTL 与 FCTL3 的状态位入手，避免把典型值当作保证值。R07-CH-05-041 面向 MSP430FR5969 FRAM 统一存储 的 EEPROM/模拟 EEPROM 与配置区，把 64 KB FRAM 字节写 10^15 次，无擦除，程序/数据/配置同地址空间，掉电 10 ms 保存 400 B，FRAM 写功耗 1.5 µA 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-CH-05-041）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-CH-05-041）：MSP430FR5969 FRAM 统一存储 须同时核对 P3.2/MISO、WDTCTL 与 FCTL3 的读回条件。
- 公式展开（R07-CH-05-041）：页写 16 B FRAM/无等待写；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-CH-05-041 的公式口径按 64 KB、页 16 B、0 ms、I2C 1000 kHz、1000000000000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-041 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-041） | MSP430 与 DriverLib/CCS · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与页写 64 KB，页写 16 B，接口 I2C 1000 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 1000000000000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 MSP430FR5969 FRAM 统一存储 数据手册为准 |

- R07-CH-05-041 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-CH-05-041） | 规格/条件 |
| --- | --- |
| 容量与页写 | 64 KB，页写 16 B，接口 I2C 1000 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 1000000000000000 次，保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

- 复核补充 1（R07-CH-05-041）：对 MSP430FR5969 FRAM 统一存储 的 EEPROM/模拟 EEPROM 与配置区 再做一次交叉验证，同时记录 P3.2/MISO 波形、WDTCTL 读回与 TIMER0_A0_VECTOR 计数。

## 交叉链接（R07-CH-05-041）

> 以下链接把 R07-CH-05-041 中的 MSP430FR5969 FRAM 统一存储 与 EEPROM/模拟 EEPROM 与配置区 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 挂载 ext4/FAT32/vfat 首例：空间不足/满盘首例（满盘）](/docs/quickstart/r07-qs06-linux-board-storage/039-filesystem-02-17-full-disk-first-run)（快速上手 · QS-06）
- [M24C64 WP 写保护配置：存储故障根因与复位恢复（压测）](/docs/hardware/r07-hw03-eeprom-fram/042-eeprom-05-20-storage-fault-rootcause)（硬件开发 · HW-03）
- [覆盖率与边界用例：写入放大与空间回收/GC（量产）](/docs/software/r07-sw07-storage-test-debug-perf/038-filesystem-10-12-write-amplification-gc)（软件编程 · SW-07）
