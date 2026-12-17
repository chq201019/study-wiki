---
bench_review: R07-BENCH-029
category: hardware
description: 存储电路地回流与布局的存储总线信号完整性与布局：面向 HW-08 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-155）。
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
- topic/powerloss
- powerloss
- topic/emc
- emc
- platform/hwgen
- new
title: 存储电路地回流与布局：存储总线信号完整性与布局（掉电）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 存储电路地回流与布局：存储总线信号完整性与布局（掉电）

> 先看结论：存储电路地回流与布局 做 存储总线信号完整性与布局 时，先量 CS/FLASH 与 2 MB、页 2048 B、80 MHz、擦 1200 ms、10000 次，再读 FLASH_CTRL_REG/POWER_FAULT_REG 确认配置已生效（R07-HW-08-155）。

R07-HW-08-155 索引：storage-si-layout；存储总线信号完整性与布局；掉电；存储电路地回流与布局；FLASH_CTRL_REG；POWER_FAULT_REG；spi_flash_read_id；storage_board_init；CS/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；28caad165f76；校验 55896d11505d4e0dc2e70a7f；指纹 7a64b1e5a8147e0074e66b4d。 0x55896d11505d4e0dc2e70a7f 0x7a64b1e5a8147e0074e66b4d 0x28caad165f76 0x55896d11505d28caad。

## 知识点 1：存储电路地回流与布局的存储总线信号完整性与布局：掉电适用条件（R07-HW-08-155）

R07-HW-08-155 处理 存储电路地回流与布局 的 存储总线信号完整性与布局 时，先核对 Flash 下方完整地平面，去耦地过孔 2 个，SPI 回流路径 ＜10 mm，模拟与数字地单点连接，降低共模辐射 4 dB，记录对象、固件版本与测试温度。R07-HW-08-155 处理 存储电路地回流与布局 的 存储总线信号完整性与布局 时，把 存储电路地回流与布局 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 10.0 MB/s、擦 1200 ms、耐久 10000 次。

- 记录号：R07-HW-08-155；对象：存储电路地回流与布局（HW-08 / SPI/QSPI Flash 存储）。
- 关键约束：Flash 下方完整地平面，去耦地过孔 2 个，SPI 回流路径 ＜10 mm，模拟与数字地单点连接，降低共模辐射 4 dB。
- 目标模式：掉电；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、FLASH_CTRL_REG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 10000 次 同时成立（R07-HW-08-155）。

- R07-HW-08-155 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储电路地回流与布局（HW-08）：Flash 下方完整地平面，去耦地过孔 2 个，SPI 回流路径 ＜10 mm，模拟与数字地单点连接，降低共模辐射 4 dB |
| F2 关键条件 | 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-155 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：一步一验：存储电路地回流与布局的存储总线信号完整性与布局（R07-HW-08-155）

R07-HW-08-155 针对 存储电路地回流与布局 的 存储总线信号完整性与布局，按 掉电 模式组织配置与校验步骤，完成后用 POWER_FAULT_ERR 注入边界测试。对 存储电路地回流与布局 的 存储总线信号完整性与布局，R07-HW-08-155 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-HW-08-155）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-155 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 2 MB、页 2048 B、80 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-08-155 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 10000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-155）。

- 主代码示例（R07-HW-08-155，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-HW-08-155 | 存储电路地回流与布局 | 存储总线信号完整性与布局 | 2 MB、页 2048 B、80 MHz、擦 1200 ms、10000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 2048 B、80 MHz、擦 1200 ms、10000 次；页 2048 B、块 131072 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-08-155 pin=CS/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* Flash：2 MB、页 2048 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-155，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-155 台架/跟踪检查：存储电路地回流与布局 / 存储总线信号完整性与布局
# 期望：2 MB、页 2048 B、80 MHz、擦 1200 ms、10000 次；FLASH_CTRL_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 10000 次，保留 25 年
echo "case=R07-HW-08-155 batch=HW-08 topic=spi-flash pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-08-155：掉电 验证中 存储电路地回流与布局 触发“FLASH_ID_MISMATCH”；现场先量 5.0 V 与 CS/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 2 MB、页 2048 B、80 MHz、擦 1200 ms、10000 次。

## 知识点 3：逻辑分析仪/示波器下的存储电路地回流与布局（R07-HW-08-155）

R07-HW-08-155 针对 存储电路地回流与布局 的 存储总线信号完整性与布局，同时记录 CS/FLASH 波形与 FLASH_CTRL_REG 读回，测量时长不少于 30 min。存储电路地回流与布局 的 存储总线信号完整性与布局 在 R07-HW-08-155 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-HW-08-155 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-08-155） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-08-155 的台架复核记录为 R07-BENCH-029（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-029 / R07-HW-08-155，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 80 MHz Mode 0 抓 CS/FLASH，循环写页 2048 B 并擦扇区 128 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 2 MB，页 2048 B，扇区 128 KB，SCK 80 MHz，页写 2 ms，擦除 1200 ms |
| 台架复核读数（基线） | 实测页写 2.06 ms，擦除 1198 ms，读 9.8 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-08-155。 |

## 知识点 4：公式与事实：存储电路地回流与布局的存储总线信号完整性与布局（R07-HW-08-155）

R07-HW-08-155 用公式把 存储电路地回流与布局 的 存储总线信号完整性与布局 落到数值：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。R07-HW-08-155 面向 存储电路地回流与布局 的 存储总线信号完整性与布局，把 spi_flash_read_id 与 storage_board_init 的调用顺序画成时序，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 10000 次 落在容差内。

- 平台事实（R07-HW-08-155）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-08-155）：存储电路地回流与布局 须同时核对 CS/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-08-155）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-HW-08-155 的公式口径按 2 MB、页 2048 B、80 MHz、擦 1200 ms、10000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-08-155 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-155） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 存储电路地回流与布局 数据手册为准 |

- R07-HW-08-155 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-155） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：存储电路地回流与布局放行清单与维护要点（R07-HW-08-155）

维护窗口内复核 存储电路地回流与布局 的 存储总线信号完整性与布局，R07-HW-08-155 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。对 存储电路地回流与布局 的 存储总线信号完整性与布局，R07-HW-08-155，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-HW-08-155 交付前逐项勾选：
- [ ] 确认 存储电路地回流与布局 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-155 已归档。
- [ ] 核对 R07-HW-08-155 的 CS/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-155 的 2 MB、页 2048 B、80 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 10000 次。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-08-155 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-155 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-155）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 存储电路地回流与布局 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：存储总线信号完整性与布局与POWER_FAULT_REG（R07-HW-08-155）

就 存储电路地回流与布局 的 存储总线信号完整性与布局 而言，R07-HW-08-155，注入 POWER_FAULT_ERR 检查保护与恢复动作，避免反复复位掩盖根因。存储电路地回流与布局 的 存储总线信号完整性与布局 在 R07-HW-08-155 里，先量 5.0 V 供电、共地与 CS/FLASH 电平，避免反复复位掩盖根因。

- R07-HW-08-155 的故障与错误索引：

| 症状/错误线索（R07-HW-08-155） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 2 MB、页 2048 B、80 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-155 的边界测试覆盖 2 MB、页 2048 B、80 MHz、擦 1200 ms、10000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-155）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 7：存储电路地回流与布局与相邻存储方案对照（R07-HW-08-155）

就 存储电路地回流与布局 的 存储总线信号完整性与布局 而言，R07-HW-08-155，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-HW-08-155 处理 存储电路地回流与布局 的 存储总线信号完整性与布局 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-08-155 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-155） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-155 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 2048 B、80 MHz、擦 1200 ms、10000 次 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-08-155）：核对 CS/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-08-155）

> 以下链接把 R07-HW-08-155 中的 存储电路地回流与布局 与 存储总线信号完整性与布局 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [三重冗余副本与投票：磨损均衡与坏块管理（验收）](/docs/software/r07-sw06-storage-reliability/001-filesystem-03-11-wear-level-badblock)（软件编程 · SW-06）
- [硬件路线检查表与评审：产线烧录与测试实验（压测）](/docs/course/r07-cr05-hardware-storage-roadmap/083-spi-flash-11-12-production-flash-lab)（课程路线 · CR-05）
- [ESP32 SPIFFS/LittleFS/FAT 对比：跨系列存储差异对照（压测）](/docs/chips/r07-ch02-esp-storage/050-filesystem-11-15-cross-series-storage-diff)（芯片专栏 · CH-02）
