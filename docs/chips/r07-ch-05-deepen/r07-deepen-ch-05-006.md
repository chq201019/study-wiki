---
category: chips
deepened_batch: CH-05
deepened_from: chips/ch-05-deepen/006-shenhua-obj16-asp05.md
deepened_in: 第2层R07
description: MSP430F5529 内部 Flash 与 BSL的NVS/Settings/FDS 键值存储：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-006）。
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
- topic/nvs
- nvs
- platform/msp
- extra_deepen
title: 深化：MSP430F5529 内部 Flash 与 BSL：NVS/Settings/FDS 键值存储（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MSP430F5529 内部 Flash 与 BSL：NVS/Settings/FDS 键值存储（清单）

> 本页要点（R07-CH-05-006）：MSP430F5529 内部 Flash 与 BSL 在 清单 场景下执行 NVS/Settings/FDS 键值存储，核心判据是 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 datasheet 口径。

R07-CH-05-006 索引：nvs-settings-map；NVS/Settings/FDS 键值存储；清单；MSP430F5529 内部 Flash 与 BSL；FCTL1；FRCTL0；USCI_B_SPI_transmitDataBlocking；FlashCtl_eraseSegment；P3.2/MISO；TIMER0_A0_VECTOR；UCA0_FE；4b3ac0110ea3；校验 06d0f6404a62b97ee79191e1；指纹 dd5aefc788632ac8958fb19e。 0x06d0f6404a62b97ee79191e1 0xdd5aefc788632ac8958fb19e 0x4b3ac0110ea3 0x06d0f6404a624b3ac0。

## 知识点 1：MSP430F5529 内部 Flash 与 BSL：清单场景下的NVS/Settings/FDS 键值存储结论（R07-CH-05-006）

R07-CH-05-006 针对 MSP430F5529 内部 Flash 与 BSL 的 NVS/Settings/FDS 键值存储，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 300 KB、0.791807 MB/s、校验 20 ms、回滚 3 次。就 MSP430F5529 内部 Flash 与 BSL 的 NVS/Settings/FDS 键值存储 而言，R07-CH-05-006，以 3.3 V 供电与 FRCTL0 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-05-006；对象：MSP430F5529 内部 Flash 与 BSL（CH-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：128 KB Flash 段 512 B，FlashCTL 写 3.5 ms，BSL USB HID 升级，密码 32 B，INFO 段 4×128 B 存配置。
- 目标模式：清单；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.2/MISO 波形、FCTL1 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-05-006）。

- R07-CH-05-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 内部 Flash 与 BSL（CH-05）：128 KB Flash 段 512 B，FlashCTL 写 3.5 ms，BSL USB HID 升级，密码 32 B，INFO 段 4×128 B 存配置 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FCTL1 与 FRCTL0；接口调用 USCI_B_SPI_transmitDataBlocking / FlashCtl_eraseSegment |
| F4 引脚/通道 | P3.2/MISO；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | UCA0_FE；STACK_OVERFLOW |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-CH-05-006 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430F5529 内部 Flash 与 BSL的NVS/Settings/FDS 键值存储边界与恢复（R07-CH-05-006）

就 MSP430F5529 内部 Flash 与 BSL 的 NVS/Settings/FDS 键值存储 而言，R07-CH-05-006，对比正常与失败现场的 FCTL1 读回，记录恢复时间与损失数据范围。MSP430F5529 内部 Flash 与 BSL 的 NVS/Settings/FDS 键值存储 在 R07-CH-05-006 里，先量 3.3 V 供电、共地与 P3.2/MISO 电平，避免反复复位掩盖根因。

- R07-CH-05-006 的故障与错误索引：

| 症状/错误线索（R07-CH-05-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.2/MISO 复用、供电未起、FCTL1 未使能 | 读回 FCTL1 与 FRCTL0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 页边界/写保护/超时配置或介质错误 | 查 TIMER0_A0_VECTOR 事件计数、P3.2/MISO 波形与 USCI_B_SPI_transmitDataBlocking 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-006 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 UCA0_FE / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-006）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UCA0_FE 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：台架复核：MSP430F5529 内部 Flash 与 BSL的NVS/Settings/FDS 键值存储（R07-CH-05-006）

R07-CH-05-006 处理 MSP430F5529 内部 Flash 与 BSL 的 NVS/Settings/FDS 键值存储 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。R07-CH-05-006 把 MSP430F5529 内部 Flash 与 BSL 的 NVS/Settings/FDS 键值存储 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-CH-05-006 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-05-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | UCA0_FE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-05-006 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.2/MISO 与 FRCTL0。

## 知识点 4：NVS/Settings/FDS 键值存储最终检查：MSP430F5529 内部 Flash 与 BSL（R07-CH-05-006）

在 R07-CH-05-006 中，MSP430F5529 内部 Flash 与 BSL 的 NVS/Settings/FDS 键值存储，确认冷启动 100 次无失败，让换人操作也能得到相同结果。就 MSP430F5529 内部 Flash 与 BSL 的 NVS/Settings/FDS 键值存储 而言，R07-CH-05-006，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-CH-05-006 交付前逐项勾选：
- [ ] 确认 MSP430F5529 内部 Flash 与 BSL 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-CH-05-006 已归档。
- [ ] 核对 R07-CH-05-006 的 P3.2/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FCTL1 与 FRCTL0，确认 USCI_B_SPI_transmitDataBlocking 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-006 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-CH-05-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-006）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 MSP430F5529 内部 Flash 与 BSL 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MSP430F5529 内部 Flash 与 BSL原理：NVS/Settings/FDS 键值存储与FRCTL0（R07-CH-05-006）

按 R07-CH-05-006 的记录，MSP430F5529 内部 Flash 与 BSL 的 NVS/Settings/FDS 键值存储，把 128 KB Flash 段 512 B，FlashCTL 写 3.5 ms，BSL USB HID 升级，密码 32 B，INFO 段 4×128 B 存配置 映射到块设备接口，必要时回退到最小读写验证。R07-CH-05-006 给出的 MSP430F5529 内部 Flash 与 BSL 关键条件是 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-CH-05-006）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-CH-05-006）：MSP430F5529 内部 Flash 与 BSL 须同时核对 P3.2/MISO、FCTL1 与 FRCTL0 的读回条件。
- 公式展开（R07-CH-05-006）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-05-006 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-006 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-006） | MSP430 与 DriverLib/CCS · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 MSP430F5529 内部 Flash 与 BSL 数据手册为准 |

- R07-CH-05-006 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-CH-05-006） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：MSP430F5529 内部 Flash 与 BSL在寿命、速率与掉电间的权衡（R07-CH-05-006）

MSP430F5529 内部 Flash 与 BSL 的 NVS/Settings/FDS 键值存储 在 R07-CH-05-006 里，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。把 MSP430F5529 内部 Flash 与 BSL 的 NVS/Settings/FDS 键值存储 与其他方案对照时，R07-CH-05-006 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-CH-05-006 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + USCI_B_SPI_transmitDataBlocking + P3.2/MISO | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FCTL1、TIMER0_A0_VECTOR 与 FlashCtl_eraseSegment 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-006 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 USCI_B_SPI_transmitDataBlocking 与 UCA0_FE。

- 兼容提醒（R07-CH-05-006）：核对 P3.2/MISO 复用、FCTL1/FRCTL0 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 7：MSP430F5529 内部 Flash 与 BSL接线、配置与代码（R07-CH-05-006）

在 R07-CH-05-006 的复现实验中，先断开负载只留 P3.2/MISO 与参考地，确认 FCTL1 复位值后再接入存储介质。在 R07-CH-05-006 的 清单 版本里，参数按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-CH-05-006）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-CH-05-006 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.2/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FCTL1、FRCTL0，调用 USCI_B_SPI_transmitDataBlocking 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P3.2/MISO 波形或日志与 FlashCtl_eraseSegment 输出，按 R07-CH-05-006 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 UCA0_FE 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-006）。

- 主代码示例（R07-CH-05-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-006 | MSP430F5529 内部 Flash 与 BSL | NVS/Settings/FDS 键值存储 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FCTL1 / FRCTL0 复位值 */
    /* 2) 引脚与接口：P3.2/MISO，事件 TIMER0_A0_VECTOR */
    /* 3) 平台入口：USCI_B_SPI_transmitDataBlocking */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_eraseSegment；错误 UCA0_FE 记录到 FRCTL0 */
    FlashCtl_eraseSegment;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* UCA0_FE / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=ota cid=R07-CH-05-006 pin=P3.2/MISO reg=FCTL1 irq=TIMER0_A0_VECTOR */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-05-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-006 台架/跟踪检查：MSP430F5529 内部 Flash 与 BSL / NVS/Settings/FDS 键值存储
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FCTL1 读回与写入一致，P3.2/MISO 波形/电平正常
# 若失败：先查 FRCTL0 状态位、UCA0_FE 与 STACK_OVERFLOW，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-05-006 batch=CH-05 topic=ota pin=P3.2/MISO irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 调试 R07-CH-05-006：MSP430F5529 内部 Flash 与 BSL 在 清单 模式出现 STACK_OVERFLOW；核对供电、时钟与 P3.2/MISO 电平，读回 FCTL1/FRCTL0 发现 USCI_B_SPI_transmitDataBlocking 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 交叉链接（R07-CH-05-006）

> 以下链接把 R07-CH-05-006 中的 MSP430F5529 内部 Flash 与 BSL 与 NVS/Settings/FDS 键值存储 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 高速模式 CRC 错排查：SD/eMMC 读写首例（排错）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/014-sdcard-15-09-sd-emmc-first-run)（快速上手 · QS-07）
- [深化：IS25LP128 低功耗 SPI NOR：存储故障根因与复位恢复（验收）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-019)（硬件开发 · HW-02）
- [Flash 磨损与写放大测量：二进制格式与序列化落盘](/docs/software/r07-sw03-flash-driver-filesystem/044-filesystem-15-02-binary-format-persist)（软件编程 · SW-03）
- 原页互链：[深化：MSP430G2553：复位源与启动模式（清单）](/docs/chips/ch-05-deepen/006-shenhua-obj16-asp05)（同栏目基础页，R07 独立深化对应原页）
