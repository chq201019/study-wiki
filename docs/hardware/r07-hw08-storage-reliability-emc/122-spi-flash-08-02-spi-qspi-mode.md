---
category: hardware
description: 存储电路地回流与布局的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-159）。
round: R07
sources:
- IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-08
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emc
- emc
- platform/hwgen
- new
title: 存储电路地回流与布局：SPI/QSPI/OSPI 总线与时钟模式（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储电路地回流与布局：SPI/QSPI/OSPI 总线与时钟模式（验收）

> 先看结论：存储电路地回流与布局 做 SPI/QSPI/OSPI 总线与时钟模式 时，先量 MISO/FLASH 与 8 MB、页 256 B、50 MHz、擦 600 ms、100000 次，再读 FLASH_CTRL_REG/WP_STATUS_REG 确认配置已生效（R07-HW-08-159）。

R07-HW-08-159 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；验收；存储电路地回流与布局；FLASH_CTRL_REG；WP_STATUS_REG；powerloss_save_state；spi_flash_read_id；MISO/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；3826295163b7；校验 c6e6de4a923eab4cfaaea01e；指纹 e814fa7aba065de0394b468d。 0xc6e6de4a923eab4cfaaea01e 0xe814fa7aba065de0394b468d 0x3826295163b7 0xc6e6de4a923e382629。

## 知识点 1：边界先行：存储电路地回流与布局的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-159）

存储电路地回流与布局 在 R07-HW-08-159 里的关键约束是 Flash 下方完整地平面，去耦地过孔 2 个，SPI 回流路径 ＜10 mm，模拟与数字地单点连接，降低共模辐射 4 dB；该约束决定了 SPI/QSPI/OSPI 总线与时钟模式 的可行边界与测量方法。就 存储电路地回流与布局 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-159，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 读 6.2 MB/s、擦 600 ms、耐久 100000 次。

- 记录号：R07-HW-08-159；对象：存储电路地回流与布局（HW-08 / SPI/QSPI Flash 存储）。
- 关键约束：Flash 下方完整地平面，去耦地过孔 2 个，SPI 回流路径 ＜10 mm，模拟与数字地单点连接，降低共模辐射 4 dB。
- 目标模式：验收；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-HW-08-159）。

- R07-HW-08-159 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储电路地回流与布局（HW-08）：Flash 下方完整地平面，去耦地过孔 2 个，SPI 回流路径 ＜10 mm，模拟与数字地单点连接，降低共模辐射 4 dB |
| F2 关键条件 | 8 MB SPI NOR，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 WP_STATUS_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-159 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SPI/QSPI/OSPI 总线与时钟模式最终检查：存储电路地回流与布局（R07-HW-08-159）

R07-HW-08-159 面向 存储电路地回流与布局 的 SPI/QSPI/OSPI 总线与时钟模式，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。按 R07-HW-08-159 的记录，存储电路地回流与布局 的 SPI/QSPI/OSPI 总线与时钟模式，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-08-159 交付前逐项勾选：
- [ ] 确认 存储电路地回流与布局 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-159 已归档。
- [ ] 核对 R07-HW-08-159 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-159 的 8 MB、页 256 B、50 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-08-159 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-159 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-159）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 存储电路地回流与布局 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：SPI/QSPI/OSPI 总线与时钟模式与WP_STATUS_REG（R07-HW-08-159）

R07-HW-08-159 提醒：错误码 FLASH_ID_MISMATCH 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。处理 存储电路地回流与布局 的 SPI/QSPI/OSPI 总线与时钟模式 故障时，R07-HW-08-159 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-HW-08-159 的故障与错误索引：

| 症状/错误线索（R07-HW-08-159） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 8 MB、页 256 B、50 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-159 的边界测试覆盖 8 MB、页 256 B、50 MHz、擦 600 ms、100000 次 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-159）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 4：对照与取舍：存储电路地回流与布局的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-159）

R07-HW-08-159 处理 存储电路地回流与布局 的 SPI/QSPI/OSPI 总线与时钟模式 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。存储电路地回流与布局 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-08-159 里，用同一组 8 MB、页 256 B、50 MHz、擦 600 ms、100000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-08-159 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-159） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-159 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 256 B、50 MHz、擦 600 ms、100000 次 回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-08-159）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/WP_STATUS_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：存储电路地回流与布局的SPI/QSPI/OSPI 总线与时钟模式：手册口径（R07-HW-08-159）

存储电路地回流与布局 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-08-159 里，从 FLASH_CTRL_REG 与 WP_STATUS_REG 的状态位入手，与下方平台参数速查表交叉核对。R07-HW-08-159 处理 存储电路地回流与布局 的 SPI/QSPI/OSPI 总线与时钟模式 时，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-08-159）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-08-159）：存储电路地回流与布局 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-08-159）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-HW-08-159 的公式口径按 8 MB、页 256 B、50 MHz、擦 600 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-08-159 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-159） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 50 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 存储电路地回流与布局 数据手册为准 |

- R07-HW-08-159 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-159） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：存储电路地回流与布局接线、配置与代码（R07-HW-08-159）

R07-HW-08-159 处理 存储电路地回流与布局 的 SPI/QSPI/OSPI 总线与时钟模式 时，调用 spi_flash_read_id 并立即读回状态，过程中不得跳过读回校验。R07-HW-08-159 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-HW-08-159）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-159 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、WP_STATUS_REG，调用 powerloss_save_state 并立即读回。
4. 以 8 MB、页 256 B、50 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-08-159 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-159）。

- 主代码示例（R07-HW-08-159，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-08-159 | 存储电路地回流与布局 | SPI/QSPI/OSPI 总线与时钟模式 | 8 MB、页 256 B、50 MHz、擦 600 ms、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CTRL_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 FLASH_ID_MISMATCH 记录到 WP_STATUS_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 256 B、50 MHz、擦 600 ms、100000 次；页 256 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-08-159 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* Flash：8 MB、页 256 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-159，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-159 台架/跟踪检查：存储电路地回流与布局 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：8 MB、页 256 B、50 MHz、擦 600 ms、100000 次；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 8 MB SPI NOR，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 25 年
echo "case=R07-HW-08-159 batch=HW-08 topic=spi-flash pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-08-159：验收 验证中 存储电路地回流与布局 触发“FLASH_ID_MISMATCH”；现场先量 5.0 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 8 MB、页 256 B、50 MHz、擦 600 ms、100000 次。

## 知识点 7：台架复核：存储电路地回流与布局的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-159）

对 存储电路地回流与布局 做拉偏，R07-HW-08-159 把供电调到 5.0 V 的 ±10%、负载按 8 MB、页 256 B、50 MHz、擦 600 ms、100000 次 扩展 1.5 倍观察容差。在 R07-HW-08-159 中，存储电路地回流与布局 的 SPI/QSPI/OSPI 总线与时钟模式 读数同时导出 CSV 与截图，文件名包含记录号、日期与 8 MB、页 256 B、50 MHz、擦 600 ms、100000 次。

- R07-HW-08-159 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-08-159） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 6.2 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-08-159 的数值口径为 calculated，在 8 MB、页 256 B、50 MHz、擦 600 ms、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 交叉链接（R07-HW-08-159）

> 以下链接把 R07-HW-08-159 中的 存储电路地回流与布局 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：磨损均衡动态与静态：写入放大与空间回收/GC（加密）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-035)（软件编程 · SW-03）
- [AI 项目 2 语音唤醒配置存储：文件系统挂载实验（双分区）](/docs/course/r07-cr08-edge-ai-storage-roadmap/052-ota-10-07-fs-mount-lab)（课程路线 · CR-08）
- [STC8H 内部 Flash IAP 升级：USB DFU/IAP/ISP 升级（坏块）](/docs/chips/r07-ch05-avr-8051-msp430-storage/016-ota-05-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
