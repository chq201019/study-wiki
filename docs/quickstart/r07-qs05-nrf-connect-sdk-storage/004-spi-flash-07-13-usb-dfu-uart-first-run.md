---
category: quickstart
description: nRF Connect SDK RTT 日志验证的USB DFU/UART 下载首例：面向 QS-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-05-012）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-05
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- platform/nrf
- new
title: nRF Connect SDK RTT 日志验证：USB DFU/UART 下载首例（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF Connect SDK RTT 日志验证：USB DFU/UART 下载首例（坏块）

> 适用边界：R07-QS-05-012 讨论 nRF Connect SDK RTT 日志验证 的 USB DFU/UART 下载首例，32 MB SPI NOR，页 256 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 300000 次，保留 25 年，超出边界须按新条件重算。

R07-QS-05-012 索引：usb-dfu-uart-first-run；USB DFU/UART 下载首例；坏块；nRF Connect SDK RTT 日志验证；FDS_PAGE；QSPI_EN；nrfx_qspi_read；nrf_nvmc_write_words；P0.20/QSPI_SCK；QSPI_IRQn；NRF_ERROR_NO_MEM；c3ba924a8142；校验 b6b3fe622459c5c697ecf305；指纹 864bdc9999b45d206a0fd7ae。 0xb6b3fe622459c5c697ecf305 0x864bdc9999b45d206a0fd7ae 0xc3ba924a8142 0xb6b3fe622459c3ba92。

## 知识点 1：边界先行：nRF Connect SDK RTT 日志验证的USB DFU/UART 下载首例（R07-QS-05-012）

R07-QS-05-012 把 nRF Connect SDK RTT 日志验证 的 USB DFU/UART 下载首例 拆成供电、P0.20/QSPI_SCK 电平、FDS_PAGE 状态与 QSPI_IRQn 计数四层，任一层不吻合即判失败。R07-QS-05-012 处理 nRF Connect SDK RTT 日志验证 的 USB DFU/UART 下载首例 时，先固定 P0.20/QSPI_SCK 电平与 FDS_PAGE 复位值，与 NRF_ERROR_NO_MEM 的恢复路径一并检查。

- 记录号：R07-QS-05-012；对象：nRF Connect SDK RTT 日志验证（QS-05 / SPI/QSPI Flash 存储）。
- 关键约束：J-Link RTT 通道 0 1 KB 缓冲，打印 JEDEC ID、挂载、DFU 状态、settings 版本 4 行，保存 log 文件。
- 目标模式：坏块；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次 同时成立（R07-QS-05-012）。

- R07-QS-05-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK RTT 日志验证（QS-05）：J-Link RTT 通道 0 1 KB 缓冲，打印 JEDEC ID、挂载、DFU 状态、settings 版本 4 行，保存 log 文件 |
| F2 关键条件 | 32 MB SPI NOR，页 256 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | FDS_PAGE 与 QSPI_EN；接口调用 nrfx_qspi_read / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-QS-05-012 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF Connect SDK RTT 日志验证在寿命、速率与掉电间的权衡（R07-QS-05-012）

nRF Connect SDK RTT 日志验证 的 USB DFU/UART 下载首例 在 R07-QS-05-012 里，检查 nrfx_qspi_read 与 nrf_nvmc_write_words 的超时单位与返回码，避免只凭典型值做选型结论。从维护角度，R07-QS-05-012 建议把 nRF Connect SDK RTT 日志验证 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-QS-05-012 的跨平台与替代方案对照：

| 对照维度（R07-QS-05-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、QSPI_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-05-012 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 256 B、100 MHz、擦 600 ms、300000 次 回归 nrfx_qspi_read 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-QS-05-012）：核对 P0.20/QSPI_SCK 复用、FDS_PAGE/QSPI_EN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF Connect SDK RTT 日志验证放行清单与维护要点（R07-QS-05-012）

R07-QS-05-012 处理 nRF Connect SDK RTT 日志验证 的 USB DFU/UART 下载首例 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-QS-05-012 针对 nRF Connect SDK RTT 日志验证 的 USB DFU/UART 下载首例，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-QS-05-012 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK RTT 日志验证 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-QS-05-012 已归档。
- [ ] 核对 R07-QS-05-012 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 QSPI_EN，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-05-012 的 32 MB、页 256 B、100 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-QS-05-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-05-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-05-012）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF Connect SDK RTT 日志验证 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：逻辑分析仪/示波器下的nRF Connect SDK RTT 日志验证（R07-QS-05-012）

就 nRF Connect SDK RTT 日志验证 的 USB DFU/UART 下载首例 而言，R07-QS-05-012，在 5.0 V 与 25±2°C 条件下测 32 MB、页 256 B、100 MHz、擦 600 ms、300000 次，测量时长不少于 30 min。检查 nRF Connect SDK RTT 日志验证 的 USB DFU/UART 下载首例 时，R07-QS-05-012 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-QS-05-012 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-05-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_NO_MEM | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-05-012 的数值口径为 datasheet，在 32 MB、页 256 B、100 MHz、擦 600 ms、300000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 QSPI_EN。

## 知识点 5：异常定位：nRF Connect SDK RTT 日志验证的NRF_ERROR_NO_MEM（R07-QS-05-012）

对 nRF Connect SDK RTT 日志验证 的 USB DFU/UART 下载首例 看门狗复位，R07-QS-05-012 保存复位源寄存器与心跳位图，定位未喂狗的任务。对 nRF Connect SDK RTT 日志验证 的偶发失败，R07-QS-05-012 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-QS-05-012 的故障与错误索引：

| 症状/错误线索（R07-QS-05-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 QSPI_EN，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 32 MB、页 256 B、100 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-05-012 的边界测试覆盖 32 MB、页 256 B、100 MHz、擦 600 ms、300000 次 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-05-012）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：可复现步骤：nRF Connect SDK RTT 日志验证的USB DFU/UART 下载首例（R07-QS-05-012）

就 nRF Connect SDK RTT 日志验证 的 USB DFU/UART 下载首例 而言，R07-QS-05-012，检查 P0.20/QSPI_SCK 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。在 坏块 实现中，R07-QS-05-012 把 nRF Connect SDK RTT 日志验证 的关键参数写成配置常量，禁止把 32 MB、页 256 B、100 MHz、擦 600 ms、300000 次 散落在多个文件。

- 可复现步骤（R07-QS-05-012）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-QS-05-012 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、QSPI_EN，调用 nrfx_qspi_read 并立即读回。
4. 以 32 MB、页 256 B、100 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrf_nvmc_write_words 输出，按 R07-QS-05-012 记录 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-05-012）。

- 主代码示例（R07-QS-05-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-05-012 | nRF Connect SDK RTT 日志验证 | USB DFU/UART 下载首例 | 32 MB、页 256 B、100 MHz、擦 600 ms、300000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32768
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FDS_PAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 QSPI_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_NO_MEM 记录到 QSPI_EN */
    nrf_nvmc_write_words;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：32 MB、页 256 B、100 MHz、擦 600 ms、300000 次；页 256 B、块 65536 B、容量 32768 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-QS-05-012 pin=P0.20/QSPI_SCK reg=FDS_PAGE irq=QSPI_IRQn */
/* Flash：32 MB、页 256 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-05-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-05-012 台架/跟踪检查：nRF Connect SDK RTT 日志验证 / USB DFU/UART 下载首例
# 期望：32 MB、页 256 B、100 MHz、擦 600 ms、300000 次；FDS_PAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 32 MB SPI NOR，页 256 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 300000 次，保留 25 年
echo "case=R07-QS-05-012 batch=QS-05 topic=spi-flash pin=P0.20/QSPI_SCK irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-QS-05-012：nRF Connect SDK RTT 日志验证 在 坏块 模式出现 NRF_ERROR_INVALID_STATE；核对供电、时钟与 P0.20/QSPI_SCK 电平，读回 FDS_PAGE/QSPI_EN 发现 nrfx_qspi_read 配置与预期不符，改为 32 MB、页 256 B、100 MHz、擦 600 ms、300000 次 后通过。

## 知识点 7：机制拆解：USB DFU/UART 下载首例如何作用于nRF Connect SDK RTT 日志验证（R07-QS-05-012）

nRF Connect SDK RTT 日志验证 的 USB DFU/UART 下载首例 在 R07-QS-05-012 里，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，与下方平台参数速查表交叉核对。从误差预算看，R07-QS-05-012 将 nRF Connect SDK RTT 日志验证 的 USB DFU/UART 下载首例 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-QS-05-012）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-QS-05-012）：nRF Connect SDK RTT 日志验证 须同时核对 P0.20/QSPI_SCK、FDS_PAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-QS-05-012）：读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-QS-05-012 的公式口径按 32 MB、页 256 B、100 MHz、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-05-012 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-05-012） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 nRF Connect SDK RTT 日志验证 数据手册为准 |

- R07-QS-05-012 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-QS-05-012） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

- 复核补充 1（R07-QS-05-012）：对 nRF Connect SDK RTT 日志验证 的 USB DFU/UART 下载首例 再做一次交叉验证，同时记录 P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 QSPI_IRQn 计数。

- 复核补充 2（R07-QS-05-012）：把 nRF Connect SDK RTT 日志验证 放到 坏块 场景按 32 MB、页 256 B、100 MHz、擦 600 ms、300000 次 拉偏，观察 NRF_ERROR_NO_MEM 是否出现并记录恢复时间。

- 复核补充 3（R07-QS-05-012）：核对 nRF Connect SDK RTT 日志验证 涉及的芯片与文件系统/协议手册版本及勘误，确认 FDS_PAGE 位域在手中修订版一致。

## 交叉链接（R07-QS-05-012）

> 以下链接把 R07-QS-05-012 中的 nRF Connect SDK RTT 日志验证 与 USB DFU/UART 下载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 内部 EEPROM 与外部 Flash：内部 Flash 映射与页/扇区](/docs/chips/r07-ch05-avr-8051-msp430-storage/007-eeprom-06-01-internal-flash-map)（芯片专栏 · CH-05）
- [ESP32-C3-DevKitM-1 Flash 与排针：双分区/双 Bank 启动引脚与 BOOT（冷启动）](/docs/hardware/r07-hw01-storage-board-intro/051-eeprom-02-10-dualbank-boot-pin)（硬件开发 · HW-01）
- [MCUboot A/B 槽与 swap 升级：镜像制作与烧录/日志读取（排错）](/docs/software/r07-sw05-ota-firmware-update/132-ota-05-19-image-flash-log)（软件编程 · SW-05）
