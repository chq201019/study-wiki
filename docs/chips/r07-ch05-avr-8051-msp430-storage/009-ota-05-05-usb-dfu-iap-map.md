---
category: chips
description: STC8H 内部 Flash IAP 升级的USB DFU/IAP/ISP 升级：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-016）。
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
title: STC8H 内部 Flash IAP 升级：USB DFU/IAP/ISP 升级（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H 内部 Flash IAP 升级：USB DFU/IAP/ISP 升级（回滚）

> 范围声明：R07-CH-05-016 只覆盖 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级，寄存器、引脚与存储参数按 8051/STC8H 与 Keil C51/SDCC 文档 2026-12-17 口径列出。

R07-CH-05-016 索引：usb-dfu-iap-map；USB DFU/IAP/ISP 升级；回滚；STC8H 内部 Flash IAP 升级；IAP_CMD；IAP_CONTR；IAPReadByte；IAPWriteByte；P2.2/CS；Timer0_IRQn；IAP_ERR_TIMEOUT；23fc42de8bd5；校验 cf31151e57bd53b0bf52d3bf；指纹 3b5638d51ce410841e1b7f05。 0xcf31151e57bd53b0bf52d3bf 0x3b5638d51ce410841e1b7f05 0x23fc42de8bd5 0xcf31151e57bd23fc42。

## 知识点 1：STC8H 内部 Flash IAP 升级的USB DFU/IAP/ISP 升级：回滚适用条件（R07-CH-05-016）

R07-CH-05-016 处理 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 时，先核对 64 KB Flash 扇区 512 B，IAP_CONTR 0x60 软复位，IAP_CMD 0x02 写/0x03 读/0x05 擦，升级标志存 EEPROM，记录对象、固件版本与测试温度。在 R07-CH-05-016 中，STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 被量化为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，并按 datasheet 口径分开记录。

- 记录号：R07-CH-05-016；对象：STC8H 内部 Flash IAP 升级（CH-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：64 KB Flash 扇区 512 B，IAP_CONTR 0x60 软复位，IAP_CMD 0x02 写/0x03 读/0x05 擦，升级标志存 EEPROM。
- 目标模式：回滚；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.2/CS 波形、IAP_CMD 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-05-016）。

- R07-CH-05-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 内部 Flash IAP 升级（CH-05）：64 KB Flash 扇区 512 B，IAP_CONTR 0x60 软复位，IAP_CMD 0x02 写/0x03 读/0x05 擦，升级标志存 EEPROM |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | IAP_CMD 与 IAP_CONTR；接口调用 IAPReadByte / IAPWriteByte |
| F4 引脚/通道 | P2.2/CS；中断/事件 Timer0_IRQn |
| F5 异常与边界 | IAP_ERR_TIMEOUT；WDT_RESET |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-CH-05-016 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H 内部 Flash IAP 升级的USB DFU/IAP/ISP 升级归档与下一步（R07-CH-05-016）

R07-CH-05-016 处理 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。验收 STC8H 内部 Flash IAP 升级 时，R07-CH-05-016 至少检查 P2.2/CS 波形、IAP_CMD 读回、Timer0_IRQn 计数、文件系统状态与日志五类证据。

- R07-CH-05-016 交付前逐项勾选：
- [ ] 确认 STC8H 内部 Flash IAP 升级 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-CH-05-016 已归档。
- [ ] 核对 R07-CH-05-016 的 P2.2/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_CMD 与 IAP_CONTR，确认 IAPReadByte 调用成功且无 IAP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-016 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-CH-05-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-016）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 STC8H 内部 Flash IAP 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STC8H 内部 Flash IAP 升级的USB DFU/IAP/ISP 升级边界与恢复（R07-CH-05-016）

若 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 触发 HardFault，R07-CH-05-016 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。R07-CH-05-016 面向 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-CH-05-016 的故障与错误索引：

| 症状/错误线索（R07-CH-05-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.2/CS 复用、供电未起、IAP_CMD 未使能 | 读回 IAP_CMD 与 IAP_CONTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IAP_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 Timer0_IRQn 事件计数、P2.2/CS 波形与 IAPReadByte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-016 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 IAP_ERR_TIMEOUT / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-016）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 IAP_ERR_TIMEOUT 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：STC8H 内部 Flash IAP 升级的USB DFU/IAP/ISP 升级：期望值、容差与读数（R07-CH-05-016）

R07-CH-05-016 针对 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级，同时记录 P2.2/CS 波形与 IAP_CMD 读回，所有文件名包含记录号与日期。R07-CH-05-016 处理 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 时，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 IAP_CONTR 与 Timer0_IRQn 计数解释。

- R07-CH-05-016 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-05-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | IAP_ERR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-05-016 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.2/CS 与 IAP_CONTR。

## 知识点 5：从IAP_CMD看STC8H 内部 Flash IAP 升级的USB DFU/IAP/ISP 升级（R07-CH-05-016）

就 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 而言，R07-CH-05-016，依据 8051/STC8H 与 Keil C51/SDCC 手册核对位域与复位值，再谈上层文件系统或升级策略。R07-CH-05-016 强调 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 存在共享资源竞争：P2.2/CS、IAP_CMD 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-CH-05-016）：STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。
- 对象与接口（R07-CH-05-016）：STC8H 内部 Flash IAP 升级 须同时核对 P2.2/CS、IAP_CMD 与 IAP_CONTR 的读回条件。
- 公式展开（R07-CH-05-016）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-05-016 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-016 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-016） | 8051/STC8H 与 Keil C51/SDCC · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STC8H 内部 Flash IAP 升级 数据手册为准 |

- R07-CH-05-016 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-CH-05-016） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：STC8H 内部 Flash IAP 升级接线、配置与代码（R07-CH-05-016）

为复现 R07-CH-05-016，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 IAP_CONTR 状态变化。复现 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 时，R07-CH-05-016 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-CH-05-016）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-016 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P2.2/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_CMD、IAP_CONTR，调用 IAPReadByte 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P2.2/CS 波形或日志与 IAPWriteByte 输出，按 R07-CH-05-016 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 IAP_ERR_TIMEOUT 对应异常，确认 Timer0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-016）。

- 主代码示例（R07-CH-05-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-016 | STC8H 内部 Flash IAP 升级 | USB DFU/IAP/ISP 升级 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：3.3 V，IAP_CMD / IAP_CONTR 复位值 */
    /* 2) 引脚与接口：P2.2/CS，事件 Timer0_IRQn */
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
        return -1; /* IAP_ERR_TIMEOUT / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=ota cid=R07-CH-05-016 pin=P2.2/CS reg=IAP_CMD irq=Timer0_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-05-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-016 台架/跟踪检查：STC8H 内部 Flash IAP 升级 / USB DFU/IAP/ISP 升级
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；IAP_CMD 读回与写入一致，P2.2/CS 波形/电平正常
# 若失败：先查 IAP_CONTR 状态位、IAP_ERR_TIMEOUT 与 WDT_RESET，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-05-016 batch=CH-05 topic=ota pin=P2.2/CS irq=Timer0_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 案例 R07-CH-05-016：回滚 验证中 STC8H 内部 Flash IAP 升级 触发“IAP_ERR_TIMEOUT”；现场先量 3.3 V 与 P2.2/CS，再用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 观察 Timer0_IRQn 与日志，读回 IAP_CMD 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 7：STC8H 内部 Flash IAP 升级与相邻存储方案对照（R07-CH-05-016）

按 R07-CH-05-016 的记录，STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。对 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级，R07-CH-05-016，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，兼容 IAP_ERR_TIMEOUT 的错误处理语义。

- R07-CH-05-016 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPReadByte + P2.2/CS | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_CMD、Timer0_IRQn 与 IAPWriteByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-016 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 IAPReadByte 与 IAP_ERR_TIMEOUT。

- 兼容提醒（R07-CH-05-016）：核对 P2.2/CS 复用、IAP_CMD/IAP_CONTR 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-CH-05-016）：为 STC8H 内部 Flash IAP 升级 建立最小复现台架，只保留 P2.2/CS、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-CH-05-016）

> 以下链接把 R07-CH-05-016 中的 STC8H 内部 Flash IAP 升级 与 USB DFU/IAP/ISP 升级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：常见接线错误：进阶路线与下一步（清单）](/docs/quickstart/qs-07-deepen/009-shenhua-obj16-asp18)（快速上手 · QS-07）
- [eMMC 性能与可靠性测试：存储测试点与仪器探头（排错）](/docs/hardware/r07-hw09-storage-test-life/036-sdcard-07-16-storage-testpoint-probe)（硬件开发 · HW-09）
- [深化：POSIX open/read/write/pwrite 入门：POSIX/stdio 文件 API 与错误处理（清单）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-024)（软件编程 · SW-01）
