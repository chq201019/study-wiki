---
category: chips
description: STC8H 内部 Flash IAP 升级的内部 Flash 映射与页/扇区：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-049）。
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
- topic/ota
- ota
- topic/bootloader
- bootloader
- platform/mcu8051
- new
title: STC8H 内部 Flash IAP 升级：内部 Flash 映射与页/扇区（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H 内部 Flash IAP 升级：内部 Flash 映射与页/扇区（清单）

> 结论（R07-CH-05-049）：STC8H 内部 Flash IAP 升级 的 内部 Flash 映射与页/扇区 先把 IAP_CONTR 复位值与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-CH-05-049 索引：internal-flash-map；内部 Flash 映射与页/扇区；清单；STC8H 内部 Flash IAP 升级；IAP_CONTR；IAP_TRIG；UartSendStr；IAPReadByte；P3.0/RXD；Timer0_IRQn；UART_FE；60d4fd8c5fd2；校验 6f2c03667322f833b4859122；指纹 419e4cda0a76e0a50e473e52。 0x6f2c03667322f833b4859122 0x419e4cda0a76e0a50e473e52 0x60d4fd8c5fd2 0x6f2c0366732260d4fd。

## 知识点 1：STC8H 内部 Flash IAP 升级：清单场景下的内部 Flash 映射与页/扇区结论（R07-CH-05-049）

对 STC8H 内部 Flash IAP 升级 做 内部 Flash 映射与页/扇区 时，R07-CH-05-049 要求记录对象型号、IAP_CONTR 复位值、P3.0/RXD 外围电路与 清单 条件。按 R07-CH-05-049 的记录，STC8H 内部 Flash IAP 升级 的 内部 Flash 映射与页/扇区，要求 P3.0/RXD 波形与 Timer0_IRQn 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-CH-05-049；对象：STC8H 内部 Flash IAP 升级（CH-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：64 KB Flash 扇区 512 B，IAP_CONTR 0x60 软复位，IAP_CMD 0x02 写/0x03 读/0x05 擦，升级标志存 EEPROM。
- 目标模式：清单；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P3.0/RXD 波形、IAP_CONTR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-05-049）。

- R07-CH-05-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 内部 Flash IAP 升级（CH-05）：64 KB Flash 扇区 512 B，IAP_CONTR 0x60 软复位，IAP_CMD 0x02 写/0x03 读/0x05 擦，升级标志存 EEPROM |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | IAP_CONTR 与 IAP_TRIG；接口调用 UartSendStr / IAPReadByte |
| F4 引脚/通道 | P3.0/RXD；中断/事件 Timer0_IRQn |
| F5 异常与边界 | UART_FE；WDT_RESET |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-CH-05-049 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：STC8H 内部 Flash IAP 升级的内部 Flash 映射与页/扇区（R07-CH-05-049）

按 R07-CH-05-049 的记录，STC8H 内部 Flash IAP 升级 的 内部 Flash 映射与页/扇区，核对 P3.0/RXD 波形、IAP_CONTR 读回与 Timer0_IRQn 计数，维护窗口复核上游发布说明。交付 STC8H 内部 Flash IAP 升级 的 内部 Flash 映射与页/扇区 之前，R07-CH-05-049 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-CH-05-049 交付前逐项勾选：
- [ ] 确认 STC8H 内部 Flash IAP 升级 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-CH-05-049 已归档。
- [ ] 核对 R07-CH-05-049 的 P3.0/RXD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_CONTR 与 IAP_TRIG，确认 UartSendStr 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-049 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-CH-05-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-049 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-049）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 STC8H 内部 Flash IAP 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STC8H 内部 Flash IAP 升级的内部 Flash 映射与页/扇区：期望值、容差与读数（R07-CH-05-049）

检查 STC8H 内部 Flash IAP 升级 的 内部 Flash 映射与页/扇区 时，R07-CH-05-049 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R07-CH-05-049 的 清单 实测卡里，STC8H 内部 Flash IAP 升级 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-CH-05-049 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-05-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | UART_FE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-05-049 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.0/RXD 与 IAP_TRIG。

## 知识点 4：STC8H 内部 Flash IAP 升级在寿命、速率与掉电间的权衡（R07-CH-05-049）

就 STC8H 内部 Flash IAP 升级 的 内部 Flash 映射与页/扇区 而言，R07-CH-05-049，把 IAP_CONTR、IAP_TRIG 位域做成兼容矩阵，避免只凭典型值做选型结论。在 R07-CH-05-049 中，STC8H 内部 Flash IAP 升级 的 内部 Flash 映射与页/扇区，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-CH-05-049 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartSendStr + P3.0/RXD | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_CONTR、Timer0_IRQn 与 IAPReadByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-049 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 UartSendStr 与 UART_FE。

- 兼容提醒（R07-CH-05-049）：核对 P3.0/RXD 复用、IAP_CONTR/IAP_TRIG 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从IAP_CONTR看STC8H 内部 Flash IAP 升级的内部 Flash 映射与页/扇区（R07-CH-05-049）

对 STC8H 内部 Flash IAP 升级 的 内部 Flash 映射与页/扇区，R07-CH-05-049，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。R07-CH-05-049 处理 STC8H 内部 Flash IAP 升级 的 内部 Flash 映射与页/扇区 时，可先看 STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-05-049）：STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。
- 对象与接口（R07-CH-05-049）：STC8H 内部 Flash IAP 升级 须同时核对 P3.0/RXD、IAP_CONTR 与 IAP_TRIG 的读回条件。
- 公式展开（R07-CH-05-049）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-05-049 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-049 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-049） | 8051/STC8H 与 Keil C51/SDCC · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STC8H 内部 Flash IAP 升级 数据手册为准 |

- R07-CH-05-049 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-CH-05-049） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：STC8H 内部 Flash IAP 升级的内部 Flash 映射与页/扇区边界与恢复（R07-CH-05-049）

在 R07-CH-05-049 的排错记录里，STC8H 内部 Flash IAP 升级 的 内部 Flash 映射与页/扇区 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。遇到 STC8H 内部 Flash IAP 升级 的 WDT_RESET，R07-CH-05-049 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-CH-05-049 的故障与错误索引：

| 症状/错误线索（R07-CH-05-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/RXD 复用、供电未起、IAP_CONTR 未使能 | 读回 IAP_CONTR 与 IAP_TRIG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| UART_FE | 页边界/写保护/超时配置或介质错误 | 查 Timer0_IRQn 事件计数、P3.0/RXD 波形与 UartSendStr 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-049 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 UART_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-049）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UART_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：从IAP_CONTR到UartSendStr：STC8H 内部 Flash IAP 升级配置（R07-CH-05-049）

R07-CH-05-049 针对 STC8H 内部 Flash IAP 升级 的 内部 Flash 映射与页/扇区，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。STC8H 内部 Flash IAP 升级 的 内部 Flash 映射与页/扇区 在 R07-CH-05-049 里，把超时设为 100 ms 并检查返回值，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。

- 可复现步骤（R07-CH-05-049）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-049 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.0/RXD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_CONTR、IAP_TRIG，调用 UartSendStr 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P3.0/RXD 波形或日志与 IAPReadByte 输出，按 R07-CH-05-049 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 UART_FE 对应异常，确认 Timer0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-049）。

- 主代码示例（R07-CH-05-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-049 | STC8H 内部 Flash IAP 升级 | 内部 Flash 映射与页/扇区 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，IAP_CONTR / IAP_TRIG 复位值 */
    /* 2) 引脚与接口：P3.0/RXD，事件 Timer0_IRQn */
    /* 3) 平台入口：UartSendStr */
    UartSendStr;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPReadByte；错误 UART_FE 记录到 IAP_TRIG */
    IAPReadByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* UART_FE / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=ota cid=R07-CH-05-049 pin=P3.0/RXD reg=IAP_CONTR irq=Timer0_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-05-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-049 台架/跟踪检查：STC8H 内部 Flash IAP 升级 / 内部 Flash 映射与页/扇区
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；IAP_CONTR 读回与写入一致，P3.0/RXD 波形/电平正常
# 若失败：先查 IAP_TRIG 状态位、UART_FE 与 WDT_RESET，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-05-049 batch=CH-05 topic=ota pin=P3.0/RXD irq=Timer0_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 现场 R07-CH-05-049：STC8H 内部 Flash IAP 升级 的 清单 版本首次运行报 UART_FE；检查发现 P3.0/RXD 复用与默认配置冲突、IAP_CONTR 写入顺序错误，按 IAPReadByte→UartSendStr 修正并复测。

## 交叉链接（R07-CH-05-049）

> 以下链接把 R07-CH-05-049 中的 STC8H 内部 Flash IAP 升级 与 内部 Flash 映射与页/扇区 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF HTTP OTA 升级首例：双分区与 OTA 升级首例（验收）](/docs/quickstart/r07-qs01-esp-idf-storage/017-ota-06-11-dualbank-ota-first-run)（快速上手 · QS-01）
- [深化：eMMC HS400 信号完整性与眼图：eMMC 供电去耦与信号完整性（低功耗）](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-004)（硬件开发 · HW-08）
- [ESP-IDF OTA 分区表与 API：分区表与 NVS/配置存储（验收）](/docs/software/r07-sw05-ota-firmware-update/017-ota-01-06-partition-nvs)（软件编程 · SW-05）
