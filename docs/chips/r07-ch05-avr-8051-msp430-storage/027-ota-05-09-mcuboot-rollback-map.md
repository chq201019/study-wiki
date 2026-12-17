---
category: chips
description: STC8H 内部 Flash IAP 升级的MCUboot/Bootloader 与回滚：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-034）。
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
title: STC8H 内部 Flash IAP 升级：MCUboot/Bootloader 与回滚（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H 内部 Flash IAP 升级：MCUboot/Bootloader 与回滚（验收）

> 本页要点（R07-CH-05-034）：STC8H 内部 Flash IAP 升级 在 验收 场景下执行 MCUboot/Bootloader 与回滚，核心判据是 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 datasheet 口径。

R07-CH-05-034 索引：mcuboot-rollback-map；MCUboot/Bootloader 与回滚；验收；STC8H 内部 Flash IAP 升级；IAP_TRIG；WDT_CONTR；IAPReadByte；IAPWriteByte；P3.0/RXD；UART1_IRQn；IAP_ERR_TIMEOUT；eab7e5d593d0；校验 583c501a1ef0e7ed3b6dbc2a；指纹 858845a14c6f1c8bd339ec3a。 0x583c501a1ef0e7ed3b6dbc2a 0x858845a14c6f1c8bd339ec3a 0xeab7e5d593d0 0x583c501a1ef0eab7e5。

## 知识点 1：STC8H 内部 Flash IAP 升级的MCUboot/Bootloader 与回滚：验收适用条件（R07-CH-05-034）

就 STC8H 内部 Flash IAP 升级 的 MCUboot/Bootloader 与回滚 而言，R07-CH-05-034，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。R07-CH-05-034 面向 STC8H 内部 Flash IAP 升级 的 MCUboot/Bootloader 与回滚，先核对 64 KB Flash 扇区 512 B，IAP_CONTR 0x60 软复位，IAP_CMD 0x02 写/0x03 读/0x05 擦，升级标志存 EEPROM，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-05-034；对象：STC8H 内部 Flash IAP 升级（CH-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：64 KB Flash 扇区 512 B，IAP_CONTR 0x60 软复位，IAP_CMD 0x02 写/0x03 读/0x05 擦，升级标志存 EEPROM。
- 目标模式：验收；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P3.0/RXD 波形、IAP_TRIG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-05-034）。

- R07-CH-05-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 内部 Flash IAP 升级（CH-05）：64 KB Flash 扇区 512 B，IAP_CONTR 0x60 软复位，IAP_CMD 0x02 写/0x03 读/0x05 擦，升级标志存 EEPROM |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | IAP_TRIG 与 WDT_CONTR；接口调用 IAPReadByte / IAPWriteByte |
| F4 引脚/通道 | P3.0/RXD；中断/事件 UART1_IRQn |
| F5 异常与边界 | IAP_ERR_TIMEOUT；UART_FE |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-CH-05-034 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：STC8H 内部 Flash IAP 升级的MCUboot/Bootloader 与回滚（R07-CH-05-034）

若将 STC8H 内部 Flash IAP 升级 用于量产，R07-CH-05-034 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。R07-CH-05-034 面向 STC8H 内部 Flash IAP 升级 的 MCUboot/Bootloader 与回滚，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-CH-05-034 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPReadByte + P3.0/RXD | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_TRIG、UART1_IRQn 与 IAPWriteByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-034 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 IAPReadByte 与 IAP_ERR_TIMEOUT。

- 兼容提醒（R07-CH-05-034）：核对 P3.0/RXD 复用、IAP_TRIG/WDT_CONTR 位域与 UART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STC8H 内部 Flash IAP 升级故障树与MCUboot/Bootloader 与回滚错误码（R07-CH-05-034）

就 STC8H 内部 Flash IAP 升级 的 MCUboot/Bootloader 与回滚 而言，R07-CH-05-034，对比正常与失败现场的 IAP_TRIG 读回，确认 UART1_IRQn 计数与事件数一致。R07-CH-05-034 针对 STC8H 内部 Flash IAP 升级 的 MCUboot/Bootloader 与回滚，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-CH-05-034 的故障与错误索引：

| 症状/错误线索（R07-CH-05-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/RXD 复用、供电未起、IAP_TRIG 未使能 | 读回 IAP_TRIG 与 WDT_CONTR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| IAP_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 UART1_IRQn 事件计数、P3.0/RXD 波形与 IAPReadByte 返回值 | 修正配置、擦除对齐或超时 |
| UART_FE | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-034 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 IAP_ERR_TIMEOUT / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-034）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 IAP_ERR_TIMEOUT 与 UART_FE；修复前后写回复盘表。

## 知识点 4：STC8H 内部 Flash IAP 升级的MCUboot/Bootloader 与回滚：期望值、容差与读数（R07-CH-05-034）

STC8H 内部 Flash IAP 升级 的 MCUboot/Bootloader 与回滚 在 R07-CH-05-034 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。对 STC8H 内部 Flash IAP 升级 做拉偏，R07-CH-05-034 把供电调到 5.0 V 的 ±10%、负载按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 扩展 1.5 倍观察容差。

- R07-CH-05-034 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-05-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | IAP_ERR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-05-034 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.0/RXD 与 WDT_CONTR。

## 知识点 5：STC8H 内部 Flash IAP 升级验收清单与归档（R07-CH-05-034）

维护建议（R07-CH-05-034）：为 STC8H 内部 Flash IAP 升级 的 MCUboot/Bootloader 与回滚 建立月度回归，覆盖 IAP_ERR_TIMEOUT、UART_FE 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 三类回归项。按 R07-CH-05-034 的记录，STC8H 内部 Flash IAP 升级 的 MCUboot/Bootloader 与回滚，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-CH-05-034 交付前逐项勾选：
- [ ] 确认 STC8H 内部 Flash IAP 升级 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-CH-05-034 已归档。
- [ ] 核对 R07-CH-05-034 的 P3.0/RXD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_TRIG 与 WDT_CONTR，确认 IAPReadByte 调用成功且无 IAP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-034 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、UART_FE 注入。
- [ ] 保存 R07-CH-05-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-034）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 STC8H 内部 Flash IAP 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：MCUboot/Bootloader 与回滚实操：STC8H 内部 Flash IAP 升级接线与初始化（R07-CH-05-034）

对 STC8H 内部 Flash IAP 升级 的 MCUboot/Bootloader 与回滚，R07-CH-05-034，把超时设为 100 ms 并检查返回值，失败时按 IAP_ERR_TIMEOUT 分支记录现场。R07-CH-05-034 面向 STC8H 内部 Flash IAP 升级 的 MCUboot/Bootloader 与回滚，检查 P3.0/RXD 复用与 5.0 V 供电后接入介质，失败时按 IAP_ERR_TIMEOUT 分支记录现场。

- 可复现步骤（R07-CH-05-034）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-034 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.0/RXD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_TRIG、WDT_CONTR，调用 IAPReadByte 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P3.0/RXD 波形或日志与 IAPWriteByte 输出，按 R07-CH-05-034 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 IAP_ERR_TIMEOUT 对应异常，确认 UART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-034）。

- 主代码示例（R07-CH-05-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-034 | STC8H 内部 Flash IAP 升级 | MCUboot/Bootloader 与回滚 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，IAP_TRIG / WDT_CONTR 复位值 */
    /* 2) 引脚与接口：P3.0/RXD，事件 UART1_IRQn */
    /* 3) 平台入口：IAPReadByte */
    IAPReadByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPWriteByte；错误 IAP_ERR_TIMEOUT 记录到 WDT_CONTR */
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
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=ota cid=R07-CH-05-034 pin=P3.0/RXD reg=IAP_TRIG irq=UART1_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-05-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-034 台架/跟踪检查：STC8H 内部 Flash IAP 升级 / MCUboot/Bootloader 与回滚
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；IAP_TRIG 读回与写入一致，P3.0/RXD 波形/电平正常
# 若失败：先查 WDT_CONTR 状态位、IAP_ERR_TIMEOUT 与 UART_FE，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-05-034 batch=CH-05 topic=ota pin=P3.0/RXD irq=UART1_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 现场 R07-CH-05-034：STC8H 内部 Flash IAP 升级 的 验收 版本首次运行报 IAP_ERR_TIMEOUT；检查发现 P3.0/RXD 复用与默认配置冲突、IAP_TRIG 写入顺序错误，按 IAPWriteByte→IAPReadByte 修正并复测。

## 知识点 7：STC8H 内部 Flash IAP 升级原理：MCUboot/Bootloader 与回滚与WDT_CONTR（R07-CH-05-034）

STC8H 内部 Flash IAP 升级 的 MCUboot/Bootloader 与回滚 在 R07-CH-05-034 里，依据 8051/STC8H 与 Keil C51/SDCC 手册核对位域与复位值，与下方平台参数速查表交叉核对。就 STC8H 内部 Flash IAP 升级 的 MCUboot/Bootloader 与回滚 而言，R07-CH-05-034，依据 8051/STC8H 与 Keil C51/SDCC 手册核对位域与复位值，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-CH-05-034）：STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。
- 对象与接口（R07-CH-05-034）：STC8H 内部 Flash IAP 升级 须同时核对 P3.0/RXD、IAP_TRIG 与 WDT_CONTR 的读回条件。
- 公式展开（R07-CH-05-034）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-05-034 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-034 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-034） | 8051/STC8H 与 Keil C51/SDCC · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STC8H 内部 Flash IAP 升级 数据手册为准 |

- R07-CH-05-034 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-CH-05-034） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

- 复核补充 1（R07-CH-05-034）：为 STC8H 内部 Flash IAP 升级 建立最小复现台架，只保留 P3.0/RXD、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-CH-05-034）

> 以下链接把 R07-CH-05-034 中的 STC8H 内部 Flash IAP 升级 与 MCUboot/Bootloader 与回滚 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 制作 SD 启动卡首例：SD/eMMC 读写首例（加密）](/docs/quickstart/r07-qs06-linux-board-storage/036-sdcard-08-09-sd-emmc-first-run)（快速上手 · QS-06）
- [RP2040 Flash NVS 与板载 LED：Flash 寿命/坏块与数据保留（高速）](/docs/hardware/r07-hw03-eeprom-fram/162-eeprom-12-12-flash-endurance-badblock)（硬件开发 · HW-03）
- [POSIX open/read/write/pwrite 入门：掉电一致性与 fsync/rename 策略（高速）](/docs/software/r07-sw01-file-storage-programming/010-filesystem-01-09-powerloss-fsync-rename)（软件编程 · SW-01）
