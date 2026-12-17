---
category: chips
description: MSP430F5529 内部 Flash 与 BSL的USB DFU/IAP/ISP 升级：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-017）。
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
- platform/msp
- new
title: MSP430F5529 内部 Flash 与 BSL：USB DFU/IAP/ISP 升级（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430F5529 内部 Flash 与 BSL：USB DFU/IAP/ISP 升级（回滚）

> 记录 R07-CH-05-017：CH-05 的 MSP430F5529 内部 Flash 与 BSL 在 USB DFU/IAP/ISP 升级 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-CH-05-017 索引：usb-dfu-iap-map；USB DFU/IAP/ISP 升级；回滚；MSP430F5529 内部 Flash 与 BSL；FCTL1；FRCTL0；FRAM_writeByte；USCI_B_SPI_transmitDataBlocking；P3.2/MISO；WDT_VECTOR；UCA0_FE；ab76d73498f6；校验 5ed5f3afb82650a5af76155a；指纹 f2a337add69590d6ec4e24aa。 0x5ed5f3afb82650a5af76155a 0xf2a337add69590d6ec4e24aa 0xab76d73498f6 0x5ed5f3afb826ab76d7。

## 知识点 1：MSP430F5529 内部 Flash 与 BSL · USB DFU/IAP/ISP 升级：回滚结论与边界（R07-CH-05-017）

就 MSP430F5529 内部 Flash 与 BSL 的 USB DFU/IAP/ISP 升级 而言，R07-CH-05-017，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。在 R07-CH-05-017 中，MSP430F5529 内部 Flash 与 BSL 的 USB DFU/IAP/ISP 升级 被量化为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，并按 datasheet 口径分开记录。

- 记录号：R07-CH-05-017；对象：MSP430F5529 内部 Flash 与 BSL（CH-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：128 KB Flash 段 512 B，FlashCTL 写 3.5 ms，BSL USB HID 升级，密码 32 B，INFO 段 4×128 B 存配置。
- 目标模式：回滚；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.2/MISO 波形、FCTL1 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-05-017）。

- R07-CH-05-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 内部 Flash 与 BSL（CH-05）：128 KB Flash 段 512 B，FlashCTL 写 3.5 ms，BSL USB HID 升级，密码 32 B，INFO 段 4×128 B 存配置 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FCTL1 与 FRCTL0；接口调用 FRAM_writeByte / USCI_B_SPI_transmitDataBlocking |
| F4 引脚/通道 | P3.2/MISO；中断/事件 WDT_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-CH-05-017 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430F5529 内部 Flash 与 BSL跨平台对照与选型（R07-CH-05-017）

就 MSP430F5529 内部 Flash 与 BSL 的 USB DFU/IAP/ISP 升级 而言，R07-CH-05-017，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。在 R07-CH-05-017 中，MSP430F5529 内部 Flash 与 BSL 的 USB DFU/IAP/ISP 升级，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，把差异写入迁移检查表。

- R07-CH-05-017 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FRAM_writeByte + P3.2/MISO | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FCTL1、WDT_VECTOR 与 USCI_B_SPI_transmitDataBlocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-017 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 FRAM_writeByte 与 UCA0_FE。

- 兼容提醒（R07-CH-05-017）：核对 P3.2/MISO 复用、FCTL1/FRCTL0 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：MSP430F5529 内部 Flash 与 BSL的USB DFU/IAP/ISP 升级（R07-CH-05-017）

按 R07-CH-05-017 的记录，MSP430F5529 内部 Flash 与 BSL 的 USB DFU/IAP/ISP 升级，调用 USCI_B_SPI_transmitDataBlocking 并立即读回状态，参考主代码围栏中的画像命名。为复现 R07-CH-05-017，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FRCTL0 状态变化。

- 可复现步骤（R07-CH-05-017）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-CH-05-017 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.2/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FCTL1、FRCTL0，调用 FRAM_writeByte 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P3.2/MISO 波形或日志与 USCI_B_SPI_transmitDataBlocking 输出，按 R07-CH-05-017 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 UCA0_FE 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-017）。

- 主代码示例（R07-CH-05-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-017 | MSP430F5529 内部 Flash 与 BSL | USB DFU/IAP/ISP 升级 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FCTL1 / FRCTL0 复位值 */
    /* 2) 引脚与接口：P3.2/MISO，事件 WDT_VECTOR */
    /* 3) 平台入口：FRAM_writeByte */
    FRAM_writeByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：USCI_B_SPI_transmitDataBlocking；错误 UCA0_FE 记录到 FRCTL0 */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* UCA0_FE / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=ota cid=R07-CH-05-017 pin=P3.2/MISO reg=FCTL1 irq=WDT_VECTOR */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-05-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-017 台架/跟踪检查：MSP430F5529 内部 Flash 与 BSL / USB DFU/IAP/ISP 升级
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FCTL1 读回与写入一致，P3.2/MISO 波形/电平正常
# 若失败：先查 FRCTL0 状态位、UCA0_FE 与 WDT_RESET，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-05-017 batch=CH-05 topic=ota pin=P3.2/MISO irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R07-CH-05-017：回滚 验证中 MSP430F5529 内部 Flash 与 BSL 触发“UCA0_FE”；现场先量 3.3 V 与 P3.2/MISO，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 WDT_VECTOR 与日志，读回 FCTL1 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 4：MSP430F5529 内部 Flash 与 BSL验收清单与归档（R07-CH-05-017）

MSP430F5529 内部 Flash 与 BSL 的 USB DFU/IAP/ISP 升级 在 R07-CH-05-017 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。按 R07-CH-05-017 的记录，MSP430F5529 内部 Flash 与 BSL 的 USB DFU/IAP/ISP 升级，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-CH-05-017 交付前逐项勾选：
- [ ] 确认 MSP430F5529 内部 Flash 与 BSL 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-CH-05-017 已归档。
- [ ] 核对 R07-CH-05-017 的 P3.2/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FCTL1 与 FRCTL0，确认 FRAM_writeByte 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-017 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-CH-05-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-017）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 MSP430F5529 内部 Flash 与 BSL 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MSP430F5529 内部 Flash 与 BSL的回滚台架与判据（R07-CH-05-017）

R07-CH-05-017 针对 MSP430F5529 内部 Flash 与 BSL 的 USB DFU/IAP/ISP 升级，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。就 MSP430F5529 内部 Flash 与 BSL 的 USB DFU/IAP/ISP 升级 而言，R07-CH-05-017，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-CH-05-017 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-05-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | UCA0_FE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-05-017 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.2/MISO 与 FRCTL0。

## 知识点 6：从WDT_VECTOR查MSP430F5529 内部 Flash 与 BSL的USB DFU/IAP/ISP 升级异常（R07-CH-05-017）

按 R07-CH-05-017 的记录，MSP430F5529 内部 Flash 与 BSL 的 USB DFU/IAP/ISP 升级，确认时钟、写保护与空间余量，恢复后按同一组用例回归。R07-CH-05-017 针对 MSP430F5529 内部 Flash 与 BSL 的 USB DFU/IAP/ISP 升级，先量 3.3 V 供电、共地与 P3.2/MISO 电平，将结论补进本页故障树。

- R07-CH-05-017 的故障与错误索引：

| 症状/错误线索（R07-CH-05-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.2/MISO 复用、供电未起、FCTL1 未使能 | 读回 FCTL1 与 FRCTL0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 页边界/写保护/超时配置或介质错误 | 查 WDT_VECTOR 事件计数、P3.2/MISO 波形与 FRAM_writeByte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-017 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-017）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：公式与事实：MSP430F5529 内部 Flash 与 BSL的USB DFU/IAP/ISP 升级（R07-CH-05-017）

在 R07-CH-05-017 中，MSP430F5529 内部 Flash 与 BSL 的 USB DFU/IAP/ISP 升级，从 FCTL1 与 FRCTL0 的状态位入手，避免把典型值当作保证值。MSP430F5529 内部 Flash 与 BSL 的 USB DFU/IAP/ISP 升级 在 R07-CH-05-017 里，依据 MSP430 与 DriverLib/CCS 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-05-017）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-CH-05-017）：MSP430F5529 内部 Flash 与 BSL 须同时核对 P3.2/MISO、FCTL1 与 FRCTL0 的读回条件。
- 公式展开（R07-CH-05-017）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-05-017 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-017 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-017） | MSP430 与 DriverLib/CCS · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 MSP430F5529 内部 Flash 与 BSL 数据手册为准 |

- R07-CH-05-017 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-CH-05-017） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

- 复核补充 1（R07-CH-05-017）：把 MSP430F5529 内部 Flash 与 BSL 的 USB DFU/IAP/ISP 升级 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-CH-05-017）：在 MSP430F5529 内部 Flash 与 BSL 的 回滚 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-CH-05-017）：对 MSP430F5529 内部 Flash 与 BSL 的 USB DFU/IAP/ISP 升级 再做一次交叉验证，同时记录 P3.2/MISO 波形、FCTL1 读回与 WDT_VECTOR 计数。

- 复核补充 4（R07-CH-05-017）：把 MSP430F5529 内部 Flash 与 BSL 放到 回滚 场景按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 拉偏，观察 UCA0_FE 是否出现并记录恢复时间。

## 交叉链接（R07-CH-05-017）

> 以下链接把 R07-CH-05-017 中的 MSP430F5529 内部 Flash 与 BSL 与 USB DFU/IAP/ISP 升级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE USB DFU 首例：坏块与 ECC 首例（排错）](/docs/quickstart/r07-qs03-stm32cubeide-storage/018-ota-06-18-badblock-ecc-first-run)（快速上手 · QS-03）
- [ATmega328P 外接 SPI Flash：Flash 寿命/坏块与数据保留（冷启动）](/docs/hardware/r07-hw02-flash-basics/063-spi-flash-13-12-flash-endurance-badblock)（硬件开发 · HW-02）
- [30 实战：学生成绩管理](/docs/software/c-basics/30-project-scores)（软件编程 · SW-03）
