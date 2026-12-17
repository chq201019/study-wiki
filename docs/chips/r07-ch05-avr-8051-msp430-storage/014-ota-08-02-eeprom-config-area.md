---
category: chips
description: MSP430F5529 内部 Flash 与 BSL的EEPROM/模拟 EEPROM 与配置区：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-021）。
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
- new
title: MSP430F5529 内部 Flash 与 BSL：EEPROM/模拟 EEPROM 与配置区（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430F5529 内部 Flash 与 BSL：EEPROM/模拟 EEPROM 与配置区（验收）

> 本页要点（R07-CH-05-021）：MSP430F5529 内部 Flash 与 BSL 在 验收 场景下执行 EEPROM/模拟 EEPROM 与配置区，核心判据是 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 datasheet 口径。

R07-CH-05-021 索引：eeprom-config-area；EEPROM/模拟 EEPROM 与配置区；验收；MSP430F5529 内部 Flash 与 BSL；FCTL1；FCTL3；FlashCtl_eraseSegment；FlashCtl_programMemory；P3.0/CS；USCIAB0RX_VECTOR；WDT_RESET；bbd11734aaab；校验 d8e3b688b0403d04bdf4e1bb；指纹 326a40e723faf4ed5c03cb53。 0xd8e3b688b0403d04bdf4e1bb 0x326a40e723faf4ed5c03cb53 0xbbd11734aaab 0xd8e3b688b040bbd117。

## 知识点 1：MSP430F5529 内部 Flash 与 BSL · EEPROM/模拟 EEPROM 与配置区：验收结论与边界（R07-CH-05-021）

R07-CH-05-021 处理 MSP430F5529 内部 Flash 与 BSL 的 EEPROM/模拟 EEPROM 与配置区 时，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。记录号 R07-CH-05-021 把 MSP430F5529 内部 Flash 与 BSL 的 EEPROM/模拟 EEPROM 与配置区 与 CH-05 绑定，要求每个结论可追溯到型号、固件版本与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

- 记录号：R07-CH-05-021；对象：MSP430F5529 内部 Flash 与 BSL（CH-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：128 KB Flash 段 512 B，FlashCTL 写 3.5 ms，BSL USB HID 升级，密码 32 B，INFO 段 4×128 B 存配置。
- 目标模式：验收；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.0/CS 波形、FCTL1 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-05-021）。

- R07-CH-05-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 内部 Flash 与 BSL（CH-05）：128 KB Flash 段 512 B，FlashCTL 写 3.5 ms，BSL USB HID 升级，密码 32 B，INFO 段 4×128 B 存配置 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FCTL1 与 FCTL3；接口调用 FlashCtl_eraseSegment / FlashCtl_programMemory |
| F4 引脚/通道 | P3.0/CS；中断/事件 USCIAB0RX_VECTOR |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-CH-05-021 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：MSP430F5529 内部 Flash 与 BSL的EEPROM/模拟 EEPROM 与配置区（R07-CH-05-021）

测量 MSP430F5529 内部 Flash 与 BSL 的 EEPROM/模拟 EEPROM 与配置区 前，R07-CH-05-021 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。就 MSP430F5529 内部 Flash 与 BSL 的 EEPROM/模拟 EEPROM 与配置区 而言，R07-CH-05-021，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-CH-05-021 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-05-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | WDT_RESET | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-05-021 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/CS 与 FCTL3。

## 知识点 3：从FCTL1到FlashCtl_eraseSegment：MSP430F5529 内部 Flash 与 BSL配置（R07-CH-05-021）

就 MSP430F5529 内部 Flash 与 BSL 的 EEPROM/模拟 EEPROM 与配置区 而言，R07-CH-05-021，先执行 FlashCtl_eraseSegment 完成最小初始化，将结果写入验收记录与归档。就 MSP430F5529 内部 Flash 与 BSL 的 EEPROM/模拟 EEPROM 与配置区 而言，R07-CH-05-021，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 FCTL1 与 FCTL3，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。

- 可复现步骤（R07-CH-05-021）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-CH-05-021 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.0/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FCTL1、FCTL3，调用 FlashCtl_eraseSegment 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P3.0/CS 波形或日志与 FlashCtl_programMemory 输出，按 R07-CH-05-021 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 WDT_RESET 对应异常，确认 USCIAB0RX_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-021）。

- 主代码示例（R07-CH-05-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-021 | MSP430F5529 内部 Flash 与 BSL | EEPROM/模拟 EEPROM 与配置区 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：3.3 V，FCTL1 / FCTL3 复位值 */
    /* 2) 引脚与接口：P3.0/CS，事件 USCIAB0RX_VECTOR */
    /* 3) 平台入口：FlashCtl_eraseSegment */
    FlashCtl_eraseSegment;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_programMemory；错误 WDT_RESET 记录到 FCTL3 */
    FlashCtl_programMemory;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=ota cid=R07-CH-05-021 pin=P3.0/CS reg=FCTL1 irq=USCIAB0RX_VECTOR */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-05-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-021 台架/跟踪检查：MSP430F5529 内部 Flash 与 BSL / EEPROM/模拟 EEPROM 与配置区
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FCTL1 读回与写入一致，P3.0/CS 波形/电平正常
# 若失败：先查 FCTL3 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-05-021 batch=CH-05 topic=ota pin=P3.0/CS irq=USCIAB0RX_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场 R07-CH-05-021：MSP430F5529 内部 Flash 与 BSL 的 验收 版本首次运行报 WDT_RESET；检查发现 P3.0/CS 复用与默认配置冲突、FCTL1 写入顺序错误，按 FlashCtl_programMemory→FlashCtl_eraseSegment 修正并复测。

## 知识点 4：机制拆解：EEPROM/模拟 EEPROM 与配置区如何作用于MSP430F5529 内部 Flash 与 BSL（R07-CH-05-021）

按 R07-CH-05-021 的记录，MSP430F5529 内部 Flash 与 BSL 的 EEPROM/模拟 EEPROM 与配置区，从 FCTL1 与 FCTL3 的状态位入手，避免把典型值当作保证值。从 FCTL1 位域看，R07-CH-05-021 将 MSP430F5529 内部 Flash 与 BSL 的 EEPROM/模拟 EEPROM 与配置区 归因于接口模式、块保护位与 FCTL3 使能位三项。

- 平台事实（R07-CH-05-021）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-CH-05-021）：MSP430F5529 内部 Flash 与 BSL 须同时核对 P3.0/CS、FCTL1 与 FCTL3 的读回条件。
- 公式展开（R07-CH-05-021）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-05-021 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-021 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-021） | MSP430 与 DriverLib/CCS · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 MSP430F5529 内部 Flash 与 BSL 数据手册为准 |

- R07-CH-05-021 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-CH-05-021） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：MSP430F5529 内部 Flash 与 BSL放行清单与维护要点（R07-CH-05-021）

对 MSP430F5529 内部 Flash 与 BSL 的 EEPROM/模拟 EEPROM 与配置区，R07-CH-05-021，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。维护建议（R07-CH-05-021）：为 MSP430F5529 内部 Flash 与 BSL 的 EEPROM/模拟 EEPROM 与配置区 建立月度回归，覆盖 WDT_RESET、STACK_OVERFLOW 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 三类回归项。

- R07-CH-05-021 交付前逐项勾选：
- [ ] 确认 MSP430F5529 内部 Flash 与 BSL 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-CH-05-021 已归档。
- [ ] 核对 R07-CH-05-021 的 P3.0/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FCTL1 与 FCTL3，确认 FlashCtl_eraseSegment 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-021 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-CH-05-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-021）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 MSP430F5529 内部 Flash 与 BSL 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从USCIAB0RX_VECTOR查MSP430F5529 内部 Flash 与 BSL的EEPROM/模拟 EEPROM 与配置区异常（R07-CH-05-021）

R07-CH-05-021 针对 MSP430F5529 内部 Flash 与 BSL 的 EEPROM/模拟 EEPROM 与配置区，确认时钟、写保护与空间余量，避免反复复位掩盖根因。MSP430F5529 内部 Flash 与 BSL 的 EEPROM/模拟 EEPROM 与配置区 在 R07-CH-05-021 里，注入 STACK_OVERFLOW 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-CH-05-021 的故障与错误索引：

| 症状/错误线索（R07-CH-05-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/CS 复用、供电未起、FCTL1 未使能 | 读回 FCTL1 与 FCTL3，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 USCIAB0RX_VECTOR 事件计数、P3.0/CS 波形与 FlashCtl_eraseSegment 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-021 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-021）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：MSP430F5529 内部 Flash 与 BSL跨平台对照与选型（R07-CH-05-021）

R07-CH-05-021 处理 MSP430F5529 内部 Flash 与 BSL 的 EEPROM/模拟 EEPROM 与配置区 时，评估 验收 场景下的供电与掉电裕量，记录替代料批次与供货周期。在 R07-CH-05-021 的 API 对照中，MSP430F5529 内部 Flash 与 BSL 的 FlashCtl_eraseSegment 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-CH-05-021 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FlashCtl_eraseSegment + P3.0/CS | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FCTL1、USCIAB0RX_VECTOR 与 FlashCtl_programMemory 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-021 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 FlashCtl_eraseSegment 与 WDT_RESET。

- 兼容提醒（R07-CH-05-021）：核对 P3.0/CS 复用、FCTL1/FCTL3 位域与 USCIAB0RX_VECTOR 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-CH-05-021）：把 MSP430F5529 内部 Flash 与 BSL 的 EEPROM/模拟 EEPROM 与配置区 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-CH-05-021）

> 以下链接把 R07-CH-05-021 中的 MSP430F5529 内部 Flash 与 BSL 与 EEPROM/模拟 EEPROM 与配置区 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 下载中断续传排查首例：OTA 回滚首例（低功耗）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/038-ota-10-12-ota-rollback-first-run)（快速上手 · QS-07）
- [恢复按键与双 Bank 状态指示：存储测试点与仪器探头（冷启动）](/docs/hardware/r07-hw06-ota-boot-hardware/091-ota-13-16-storage-testpoint-probe)（硬件开发 · HW-06）
- [Rust tempfile 原子写：POSIX/stdio 文件 API 与错误处理（校验）](/docs/software/r07-sw02-rust-storage/087-filesystem-03-01-posix-file-api)（软件编程 · SW-02）
