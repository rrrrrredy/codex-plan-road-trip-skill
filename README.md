# plan-road-trip

[中文](README.md) | [English](README.en.md)

一个用于复杂跨城自驾规划的 Codex Skill。它覆盖需求澄清、路线比较、证据整理、逐日行程、纯电补能、携宠限制、安全改线、Markdown/PDF、公开脱敏副本和交互网站验收。

仓库同时提供中文与英文版本，两者能力和测试规则一致。安装时选择一种语言即可。

## 适用场景

- 固定出发与返程时间，要求日落前结束驾驶
- 纯电车长途补能、薄弱充电路段与备用路线
- 携宠住宿、景区准入、用餐与寄存边界
- 高海拔、冰雪、横风、封路等季节风险
- 每天需要完整的驾驶、充电、游玩、住宿、餐饮与提醒
- 需要个人版和公开脱敏版两套交付物

## 选择语言

| 版本 | 仓库目录 | Release 文件 |
|---|---|---|
| 中文 | `zh/plan-road-trip/` | `plan-road-trip-zh-v1.1.0.zip` |
| English | `plan-road-trip/` | `plan-road-trip-en-v1.1.0.zip` |

两个 ZIP 解压后的顶层目录都叫 `plan-road-trip/`，Skill ID 均为 `plan-road-trip`。不要同时安装两个语言版本。

## 安装

推荐在 Codex 中调用 `$skill-installer`：

```text
使用 $skill-installer 安装 https://github.com/rrrrrredy/codex-plan-road-trip-skill 中 zh/plan-road-trip 目录的 Skill。
```

也可以从 [Releases](https://github.com/rrrrrredy/codex-plan-road-trip-skill/releases) 下载中文 ZIP，解压后把 `plan-road-trip` 文件夹复制到 `$HOME/.agents/skills/`。只希望当前仓库使用时，可复制到 `$REPO_ROOT/.agents/skills/`。Codex 通常会自动发现新 Skill；若没有出现，再重新启动 Codex。

目录位置与加载规则见 [OpenAI 官方 Skill 文档](https://developers.openai.com/codex/skills)。

ZIP 只包含 Skill 所需的 8 个文件，不含 Cookie、Token、原始社交平台数据或示例中的私人行程。

## 使用

```text
使用 $plan-road-trip 帮我规划一段跨省纯电自驾。先收集和澄清需求，路线确认前不要生成终稿。
```

Skill 会先识别硬约束和缺失信息，再比较真实可执行的路线。遇到互相冲突的要求时，它会指出冲突并让使用者选择，不会直接拼出一份看似完整的行程。

## 文件结构

```text
plan-road-trip/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── daily-plan-contract.md
│   ├── intake-and-route.md
│   ├── release-and-qa.md
│   └── research-and-evidence.md
└── scripts/
    ├── audit_plan.py
    └── self_test.py
```

## 验证

运行 11 项本地回归测试：

```bash
python zh/plan-road-trip/scripts/self_test.py
```

审计一份已经生成的 Markdown：

```bash
python zh/plan-road-trip/scripts/audit_plan.py --plan plan.md --config audit-config.json
```

审计脚本只验证标题、日期段结构、住宿餐饮数量、连续驾驶标记、隐私词和过程语言等确定性规则。道路方向、实时充电、里程算术、日照、法规与宠物政策仍需单独核验。

## 研究边界

Skill 可以把小红书等旅行笔记作为路线线索，但要求区分游客、商家和广告，读取影响决策的图文或视频内容，并用政府、运营商、地图、OTA 或电话完成关键事实闭环。它不会绕过登录、安全验证、验证码、频率限制或平台权限，也不包含社交媒体发布操作。

## 许可证

[MIT License](LICENSE)
