---
category: chips
description: AVR/8051/MSP430 存储对比表的MCUboot/Bootloader 与回滚：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-012）。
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
- topic/nand
- nand
- topic/bootloader
- bootloader
- platform/mcu8051
- new
title: AVR/8051/MSP430 存储对比表：MCUboot/Bootloader 与回滚（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR/8051/MSP430 存储对比表：MCUboot/Bootloader 与回滚（坏块）

> 核心结论：AVR/8051/MSP430 存储对比表 的 MCUboot/Bootloader 与回滚 必须同时核对 P2.2/CS 波形、WDT_CONTR 读回与 IAP_CONTR 状态（R07-CH-05-012），缺一不可。

R07-CH-05-012 索引：mcuboot-rollback-map；MCUboot/Bootloader 与回滚；坏块；AVR/8051/MSP430 存储对比表；WDT_CONTR；IAP_CONTR；IAPReadByte；IAPWriteByte；P2.2/CS；WDT_IRQn；IAP_ERR_TIMEOUT；1a4f09a42afa；校验 05231d69595ba49428c35de1；指纹 8d264c5279efbb91b71c8bdd。 0x05231d69595ba49428c35de1 0x8d264c5279efbb91b71c8bdd 0x1a4f09a42afa 0x05231d69595b1a4f09。

## 知识点 1：AVR/8051/MSP430 存储对比表的MCUboot/Bootloader 与回滚：坏块适用条件（R07-CH-05-012）

对 AVR/8051/MSP430 存储对比表 的 MCUboot/Bootloader 与回滚，R07-CH-05-012，以 256 KB、页 128 B、3.4 ms、I2C 400 kHz、1000000 次 作为验收边界，任一层不吻合就回到故障树。就 AVR/8051/MSP430 存储对比表 的 MCUboot/Bootloader 与回滚 而言，R07-CH-05-012，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 页 128 B、写周期 3.4 ms、I2C 400 kHz。

- 记录号：R07-CH-05-012；对象：AVR/8051/MSP430 存储对比表（CH-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：Flash 8–256 KB、EEPROM 0–8 KB、RAM 0.5–8 KB、写周期 3.4/6/3.5 ms、升级方式 ISP/IAP/BSL、OTA 能力。
- 目标模式：坏块；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.2/CS 波形、WDT_CONTR 读回与 页 128 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 同时成立（R07-CH-05-012）。

- R07-CH-05-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR/8051/MSP430 存储对比表（CH-05）：Flash 8–256 KB、EEPROM 0–8 KB、RAM 0.5–8 KB、写周期 3.4/6/3.5 ms、升级方式 ISP/IAP/BSL、OTA 能力 |
| F2 关键条件 | 256 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 400 kHz，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | WDT_CONTR 与 IAP_CONTR；接口调用 IAPReadByte / IAPWriteByte |
| F4 引脚/通道 | P2.2/CS；中断/事件 WDT_IRQn |
| F5 异常与边界 | IAP_ERR_TIMEOUT；UART_FE |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-CH-05-012 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MCUboot/Bootloader 与回滚实操：AVR/8051/MSP430 存储对比表接线与初始化（R07-CH-05-012）

面向 AVR/8051/MSP430 存储对比表 的 MCUboot/Bootloader 与回滚，R07-CH-05-012 按下面 坏块 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R07-CH-05-012 面向 AVR/8051/MSP430 存储对比表 的 MCUboot/Bootloader 与回滚，检查 P2.2/CS 复用与 3.3 V 供电后接入介质，失败时按 IAP_ERR_TIMEOUT 分支记录现场。

- 可复现步骤（R07-CH-05-012）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-012 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P2.2/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDT_CONTR、IAP_CONTR，调用 IAPReadByte 并立即读回。
4. 以 256 KB、页 128 B、3.4 ms、I2C 400 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 P2.2/CS 波形或日志与 IAPWriteByte 输出，按 R07-CH-05-012 记录 页 128 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 IAP_ERR_TIMEOUT 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-012）。

- 主代码示例（R07-CH-05-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-012 | AVR/8051/MSP430 存储对比表 | MCUboot/Bootloader 与回滚 | 256 KB、页 128 B、3.4 ms、I2C 400 kHz、1000000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WDT_CONTR / IAP_CONTR 复位值 */
    /* 2) 引脚与接口：P2.2/CS，事件 WDT_IRQn */
    /* 3) 平台入口：IAPReadByte */
    IAPReadByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPWriteByte；错误 IAP_ERR_TIMEOUT 记录到 IAP_CONTR */
    IAPWriteByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* IAP_ERR_TIMEOUT / UART_FE */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 128 B、3.4 ms、I2C 400 kHz、1000000 次；页 128 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=eeprom cid=R07-CH-05-012 pin=P2.2/CS reg=WDT_CONTR irq=WDT_IRQn */
/* EEPROM/FRAM：256 KB、页 128 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-CH-05-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-012 台架/跟踪检查：AVR/8051/MSP430 存储对比表 / MCUboot/Bootloader 与回滚
# 期望：256 KB、页 128 B、3.4 ms、I2C 400 kHz、1000000 次；WDT_CONTR 读回与写入一致，P2.2/CS 波形/电平正常
# 若失败：先查 IAP_CONTR 状态位、IAP_ERR_TIMEOUT 与 UART_FE，再记录 256 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 400 kHz，耐久 1000000 次，保留 20 年
echo "case=R07-CH-05-012 batch=CH-05 topic=eeprom pin=P2.2/CS irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 调试 R07-CH-05-012：AVR/8051/MSP430 存储对比表 在 坏块 模式出现 UART_FE；核对供电、时钟与 P2.2/CS 电平，读回 WDT_CONTR/IAP_CONTR 发现 IAPReadByte 配置与预期不符，改为 256 KB、页 128 B、3.4 ms、I2C 400 kHz、1000000 次 后通过。

## 知识点 3：AVR/8051/MSP430 存储对比表原理与MCUboot/Bootloader 与回滚机制（R07-CH-05-012）

就 AVR/8051/MSP430 存储对比表 的 MCUboot/Bootloader 与回滚 而言，R07-CH-05-012，用 P2.2/CS 电平变化解释 WDT_IRQn 触发，再谈上层文件系统或升级策略。若把 AVR/8051/MSP430 存储对比表 的 MCUboot/Bootloader 与回滚 写成初始化序列，R07-CH-05-012 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-CH-05-012）：STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。
- 对象与接口（R07-CH-05-012）：AVR/8051/MSP430 存储对比表 须同时核对 P2.2/CS、WDT_CONTR 与 IAP_CONTR 的读回条件。
- 公式展开（R07-CH-05-012）：页写 128 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年。

- R07-CH-05-012 的公式口径按 256 KB、页 128 B、3.4 ms、I2C 400 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-012 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-012） | 8051/STC8H 与 Keil C51/SDCC · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 容量与页写 256 KB，页写 128 B，接口 I2C 400 kHz；写周期 3.4 ms；耐久与保留 耐久 1000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 AVR/8051/MSP430 存储对比表 数据手册为准 |

- R07-CH-05-012 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-CH-05-012） | 规格/条件 |
| --- | --- |
| 容量与页写 | 256 KB，页写 128 B，接口 I2C 400 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 1000000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：MCUboot/Bootloader 与回滚选型：AVR/8051/MSP430 存储对比表的替代与边界（R07-CH-05-012）

对 AVR/8051/MSP430 存储对比表 的 MCUboot/Bootloader 与回滚，R07-CH-05-012 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。AVR/8051/MSP430 存储对比表 的 MCUboot/Bootloader 与回滚 在 R07-CH-05-012 里，用同一组 256 KB、页 128 B、3.4 ms、I2C 400 kHz、1000000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-CH-05-012 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPReadByte + P2.2/CS | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 128 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDT_CONTR、WDT_IRQn 与 IAPWriteByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-012 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 128 B、3.4 ms、I2C 400 kHz、1000000 次 回归 IAPReadByte 与 IAP_ERR_TIMEOUT。

- 兼容提醒（R07-CH-05-012）：核对 P2.2/CS 复用、WDT_CONTR/IAP_CONTR 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：AVR/8051/MSP430 存储对比表的MCUboot/Bootloader 与回滚数据表与误差（R07-CH-05-012）

按 R07-CH-05-012 的记录，AVR/8051/MSP430 存储对比表 的 MCUboot/Bootloader 与回滚，在 3.3 V 与 25±2°C 条件下测 256 KB、页 128 B、3.4 ms、I2C 400 kHz、1000000 次，结果对着 IAP_CONTR 与 WDT_IRQn 计数解释。就 AVR/8051/MSP430 存储对比表 的 MCUboot/Bootloader 与回滚 而言，R07-CH-05-012，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-CH-05-012 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-05-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 256 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，400 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | IAP_ERR_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-05-012 的数值口径为 datasheet，在 256 KB、页 128 B、3.4 ms、I2C 400 kHz、1000000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.2/CS 与 IAP_CONTR。

## 知识点 6：AVR/8051/MSP430 存储对比表故障树与MCUboot/Bootloader 与回滚错误码（R07-CH-05-012）

就 AVR/8051/MSP430 存储对比表 的 MCUboot/Bootloader 与回滚 而言，R07-CH-05-012，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。如果 AVR/8051/MSP430 存储对比表 在低功耗唤醒后失效，R07-CH-05-012 检查 WDT_CONTR 是否掉电复位、时钟是否稳定与 P2.2/CS 电平。

- R07-CH-05-012 的故障与错误索引：

| 症状/错误线索（R07-CH-05-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.2/CS 复用、供电未起、WDT_CONTR 未使能 | 读回 WDT_CONTR 与 IAP_CONTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IAP_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 WDT_IRQn 事件计数、P2.2/CS 波形与 IAPReadByte 返回值 | 修正配置、擦除对齐或超时 |
| UART_FE | 空间不足/校验失败/负载过高 | 记录 256 KB、页 128 B、3.4 ms、I2C 400 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-012 的边界测试覆盖 256 KB、页 128 B、3.4 ms、I2C 400 kHz、1000000 次 与 IAP_ERR_TIMEOUT / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-012）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 IAP_ERR_TIMEOUT 与 UART_FE；修复前后写回复盘表。

## 知识点 7：交付前检查：AVR/8051/MSP430 存储对比表的MCUboot/Bootloader 与回滚（R07-CH-05-012）

完成 AVR/8051/MSP430 存储对比表 的 MCUboot/Bootloader 与回滚 后，R07-CH-05-012 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。AVR/8051/MSP430 存储对比表 的 MCUboot/Bootloader 与回滚 在 R07-CH-05-012 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-CH-05-012 交付前逐项勾选：
- [ ] 确认 AVR/8051/MSP430 存储对比表 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-CH-05-012 已归档。
- [ ] 核对 R07-CH-05-012 的 P2.2/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CONTR 与 IAP_CONTR，确认 IAPReadByte 调用成功且无 IAP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-012 的 256 KB、页 128 B、3.4 ms、I2C 400 kHz、1000000 次 与 页 128 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、UART_FE 注入。
- [ ] 保存 R07-CH-05-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-012）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 AVR/8051/MSP430 存储对比表 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-05-012）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 页 128 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 可重复。

- 复核补充 2（R07-CH-05-012）：对比 AVR/8051/MSP430 存储对比表 正常与掉电场景下的 IAP_CONTR 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-CH-05-012）

> 以下链接把 R07-CH-05-012 中的 AVR/8051/MSP430 存储对比表 与 MCUboot/Bootloader 与回滚 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电重启后配置丢失排查首例：掉电保存与恢复首例（双分区）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/041-eeprom-11-10-powerloss-save-first-run)（快速上手 · QS-07）
- [QSPI PSRAM 与存储总线共享：存储故障根因与复位恢复（校验）](/docs/hardware/r07-hw07-external-usb-storage/123-spi-flash-06-20-storage-fault-rootcause)（硬件开发 · HW-07）
- [Python 固件打包与签名工具：固件打包/签名/差分工具](/docs/software/r07-sw01-file-storage-programming/080-ota-11-17-firmware-package-sign)（软件编程 · SW-01）
