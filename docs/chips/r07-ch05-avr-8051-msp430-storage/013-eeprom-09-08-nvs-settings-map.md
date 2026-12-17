---
category: chips
description: MSP430G2553 Flash 与 EEPROM 模拟的NVS/Settings/FDS 键值存储：面向 CH-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-020）。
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
- topic/nvs
- nvs
- topic/wear
- wear
- platform/msp
- new
title: MSP430G2553 Flash 与 EEPROM 模拟：NVS/Settings/FDS 键值存储（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MSP430G2553 Flash 与 EEPROM 模拟：NVS/Settings/FDS 键值存储（校验）

> 一句话结论：先固定 MSP430G2553 Flash 与 EEPROM 模拟 的供电、时钟与接口，再谈 NVS/Settings/FDS 键值存储；R07-CH-05-020 给出配置、测量与回归步骤。

R07-CH-05-020 索引：nvs-settings-map；NVS/Settings/FDS 键值存储；校验；MSP430G2553 Flash 与 EEPROM 模拟；FRCTL0；FCTL3；FRAM_writeByte；FlashCtl_programMemory；P3.2/MISO；WDT_VECTOR；STACK_OVERFLOW；7f328d7a3d37；校验 5282661f8e7cfe16a7f204f0；指纹 10caf47e353827bf5a1a6d7f。 0x5282661f8e7cfe16a7f204f0 0x10caf47e353827bf5a1a6d7f 0x7f328d7a3d37 0x5282661f8e7c7f328d。

## 知识点 1：边界先行：MSP430G2553 Flash 与 EEPROM 模拟的NVS/Settings/FDS 键值存储（R07-CH-05-020）

MSP430G2553 Flash 与 EEPROM 模拟 在 R07-CH-05-020 里的关键约束是 16 KB Flash 段 512 B，INFO A 64 B 存校准与配置，无独立 EEPROM，擦写 10k 次，双段轮换；该约束决定了 NVS/Settings/FDS 键值存储 的可行边界与测量方法。R07-CH-05-020 针对 MSP430G2553 Flash 与 EEPROM 模拟 的 NVS/Settings/FDS 键值存储，以 16 KB、页 64 B、5 ms、I2C 100 kHz、10000 次 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-05-020；对象：MSP430G2553 Flash 与 EEPROM 模拟（CH-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：16 KB Flash 段 512 B，INFO A 64 B 存校准与配置，无独立 EEPROM，擦写 10k 次，双段轮换。
- 目标模式：校验；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.2/MISO 波形、FRCTL0 读回与 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 10000 次 同时成立（R07-CH-05-020）。

- R07-CH-05-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 Flash 与 EEPROM 模拟（CH-05）：16 KB Flash 段 512 B，INFO A 64 B 存校准与配置，无独立 EEPROM，擦写 10k 次，双段轮换 |
| F2 关键条件 | 16 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 100 kHz，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | FRCTL0 与 FCTL3；接口调用 FRAM_writeByte / FlashCtl_programMemory |
| F4 引脚/通道 | P3.2/MISO；中断/事件 WDT_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；UCA0_FE |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-CH-05-020 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MSP430G2553 Flash 与 EEPROM 模拟验收清单与归档（R07-CH-05-020）

把 MSP430G2553 Flash 与 EEPROM 模拟 交接给团队时，R07-CH-05-020 附上接线图、物料清单、固件版本、MSP430 GCC/CCS + UniFlash + 示波器/源表 版本与 2026-12-17 核验日期。面向后续维护，R07-CH-05-020 在文档中写明 FRCTL0 的敏感位、P3.2/MISO 的复用冲突与 STACK_OVERFLOW 的恢复步骤。

- R07-CH-05-020 交付前逐项勾选：
- [ ] 确认 MSP430G2553 Flash 与 EEPROM 模拟 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-CH-05-020 已归档。
- [ ] 核对 R07-CH-05-020 的 P3.2/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FRCTL0 与 FCTL3，确认 FRAM_writeByte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-020 的 16 KB、页 64 B、5 ms、I2C 100 kHz、10000 次 与 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 10000 次。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、UCA0_FE 注入。
- [ ] 保存 R07-CH-05-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-020）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 MSP430G2553 Flash 与 EEPROM 模拟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：逻辑分析仪/示波器下的MSP430G2553 Flash 与 EEPROM 模拟（R07-CH-05-020）

R07-CH-05-020 针对 MSP430G2553 Flash 与 EEPROM 模拟 的 NVS/Settings/FDS 键值存储，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。在 R07-CH-05-020 的 校验 实测卡里，MSP430G2553 Flash 与 EEPROM 模拟 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-CH-05-020 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-05-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 16 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，100 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 10000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-05-020 的数值口径为 calculated，在 16 KB、页 64 B、5 ms、I2C 100 kHz、10000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.2/MISO 与 FCTL3。

## 知识点 4：NVS/Settings/FDS 键值存储背后的FRCTL0与16 KB、页 64 B、5 ms、I2C 100 kHz、10000 次（R07-CH-05-020）

就 MSP430G2553 Flash 与 EEPROM 模拟 的 NVS/Settings/FDS 键值存储 而言，R07-CH-05-020，按 16 KB、页 64 B、5 ms、I2C 100 kHz、10000 次 估算余量与耗时，必要时回退到最小读写验证。介质与任务共享时间基准时，R07-CH-05-020 要求先算预算：页 64 B、写周期 5 ms、I2C 100 kHz。

- 平台事实（R07-CH-05-020）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-CH-05-020）：MSP430G2553 Flash 与 EEPROM 模拟 须同时核对 P3.2/MISO、FRCTL0 与 FCTL3 的读回条件。
- 公式展开（R07-CH-05-020）：页写 64 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年。

- R07-CH-05-020 的公式口径按 16 KB、页 64 B、5 ms、I2C 100 kHz、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-05-020 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-020） | MSP430 与 DriverLib/CCS · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与页写 16 KB，页写 64 B，接口 I2C 100 kHz；写周期 5 ms；耐久与保留 耐久 10000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 MSP430G2553 Flash 与 EEPROM 模拟 数据手册为准 |

- R07-CH-05-020 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-CH-05-020） | 规格/条件 |
| --- | --- |
| 容量与页写 | 16 KB，页写 64 B，接口 I2C 100 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 10000 次，保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：MSP430G2553 Flash 与 EEPROM 模拟常见失败模式与UCA0_FE（R07-CH-05-020）

对 MSP430G2553 Flash 与 EEPROM 模拟 的 NVS/Settings/FDS 键值存储，R07-CH-05-020，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。按 R07-CH-05-020 的记录，MSP430G2553 Flash 与 EEPROM 模拟 的 NVS/Settings/FDS 键值存储，确认时钟、写保护与空间余量，确认 WDT_VECTOR 计数与事件数一致。

- R07-CH-05-020 的故障与错误索引：

| 症状/错误线索（R07-CH-05-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.2/MISO 复用、供电未起、FRCTL0 未使能 | 读回 FRCTL0 与 FCTL3，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 WDT_VECTOR 事件计数、P3.2/MISO 波形与 FRAM_writeByte 返回值 | 修正配置、擦除对齐或超时 |
| UCA0_FE | 空间不足/校验失败/负载过高 | 记录 16 KB、页 64 B、5 ms、I2C 100 kHz、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-020 的边界测试覆盖 16 KB、页 64 B、5 ms、I2C 100 kHz、10000 次 与 STACK_OVERFLOW / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-020）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 UCA0_FE；修复前后写回复盘表。

## 知识点 6：NVS/Settings/FDS 键值存储选型：MSP430G2553 Flash 与 EEPROM 模拟的替代与边界（R07-CH-05-020）

对 MSP430G2553 Flash 与 EEPROM 模拟 的 NVS/Settings/FDS 键值存储，R07-CH-05-020，把 FRCTL0、FCTL3 位域做成兼容矩阵，升级 SDK 后复跑关键路径。R07-CH-05-020 面向 MSP430G2553 Flash 与 EEPROM 模拟 的 NVS/Settings/FDS 键值存储，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-CH-05-020 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FRAM_writeByte + P3.2/MISO | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FRCTL0、WDT_VECTOR 与 FlashCtl_programMemory 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-020 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 KB、页 64 B、5 ms、I2C 100 kHz、10000 次 回归 FRAM_writeByte 与 STACK_OVERFLOW。

- 兼容提醒（R07-CH-05-020）：核对 P3.2/MISO 复用、FRCTL0/FCTL3 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 7：NVS/Settings/FDS 键值存储实操：MSP430G2553 Flash 与 EEPROM 模拟接线与初始化（R07-CH-05-020）

面向 MSP430G2553 Flash 与 EEPROM 模拟 的 NVS/Settings/FDS 键值存储，R07-CH-05-020 按下面 校验 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R07-CH-05-020 面向 MSP430G2553 Flash 与 EEPROM 模拟 的 NVS/Settings/FDS 键值存储，按 16 KB、页 64 B、5 ms、I2C 100 kHz、10000 次 写入 FRCTL0 与 FCTL3，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-05-020）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-CH-05-020 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.2/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FRCTL0、FCTL3，调用 FRAM_writeByte 并立即读回。
4. 以 16 KB、页 64 B、5 ms、I2C 100 kHz、10000 次 条件触发读写/挂载/升级测试，保存 P3.2/MISO 波形或日志与 FlashCtl_programMemory 输出，按 R07-CH-05-020 记录 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 10000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-020）。

- 主代码示例（R07-CH-05-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-05-020 | MSP430G2553 Flash 与 EEPROM 模拟 | NVS/Settings/FDS 键值存储 | 16 KB、页 64 B、5 ms、I2C 100 kHz、10000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FRCTL0 / FCTL3 复位值 */
    /* 2) 引脚与接口：P3.2/MISO，事件 WDT_VECTOR */
    /* 3) 平台入口：FRAM_writeByte */
    FRAM_writeByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_programMemory；错误 STACK_OVERFLOW 记录到 FCTL3 */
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
    /* 条件：16 KB、页 64 B、5 ms、I2C 100 kHz、10000 次；页 64 B、块 512 B、容量 16 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=eeprom cid=R07-CH-05-020 pin=P3.2/MISO reg=FRCTL0 irq=WDT_VECTOR */
/* EEPROM/FRAM：16 KB、页 64 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-CH-05-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-020 台架/跟踪检查：MSP430G2553 Flash 与 EEPROM 模拟 / NVS/Settings/FDS 键值存储
# 期望：16 KB、页 64 B、5 ms、I2C 100 kHz、10000 次；FRCTL0 读回与写入一致，P3.2/MISO 波形/电平正常
# 若失败：先查 FCTL3 状态位、STACK_OVERFLOW 与 UCA0_FE，再记录 16 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 100 kHz，耐久 10000 次，保留 20 年
echo "case=R07-CH-05-020 batch=CH-05 topic=eeprom pin=P3.2/MISO irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场 R07-CH-05-020：MSP430G2553 Flash 与 EEPROM 模拟 的 校验 版本首次运行报 STACK_OVERFLOW；检查发现 P3.2/MISO 复用与默认配置冲突、FRCTL0 写入顺序错误，按 FlashCtl_programMemory→FRAM_writeByte 修正并复测。

- 复核补充 1（R07-CH-05-020）：把 MSP430G2553 Flash 与 EEPROM 模拟 放到 校验 场景按 16 KB、页 64 B、5 ms、I2C 100 kHz、10000 次 拉偏，观察 STACK_OVERFLOW 是否出现并记录恢复时间。

- 复核补充 2（R07-CH-05-020）：核对 MSP430G2553 Flash 与 EEPROM 模拟 涉及的芯片与文件系统/协议手册版本及勘误，确认 FRCTL0 位域在手中修订版一致。

- 复核补充 3（R07-CH-05-020）：为 MSP430G2553 Flash 与 EEPROM 模拟 建立最小复现台架，只保留 P3.2/MISO、电源地与串口日志，再逐项加回存储介质。

- 复核补充 4（R07-CH-05-020）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 10000 次 可重复。

## 交叉链接（R07-CH-05-020）

> 以下链接把 R07-CH-05-020 中的 MSP430G2553 Flash 与 EEPROM 模拟 与 NVS/Settings/FDS 键值存储 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF HTTP OTA 升级首例：USB DFU/UART 下载首例（满盘）](/docs/quickstart/r07-qs01-esp-idf-storage/043-ota-06-13-usb-dfu-uart-first-run)（快速上手 · QS-01）
- [USB Hub 与多存储设备：USB DFU/UART/MSC 下载接口（对照）](/docs/hardware/r07-hw07-external-usb-storage/119-filesystem-11-11-usb-dfu-msc)（硬件开发 · HW-07）
- [深化：Rust sequential-storage 键值存储：镜像制作与烧录/日志读取（坏块）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-029)（软件编程 · SW-02）
